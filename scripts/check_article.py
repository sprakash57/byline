#!/usr/bin/env python3
"""Structural checker for byline HTML drafts.

Usage: python3 scripts/check_article.py FILE.html [FILE.html ...]
Exit code 0 when every file passes, 1 otherwise. Standard library only.
"""
from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from urllib.parse import quote

BODY_TAGS = {
    "h1", "h2", "h3", "p", "strong", "em", "a", "ul", "ol", "li", "blockquote",
    "pre", "code", "hr", "figure", "img", "br",
}
BODY_ATTRS = {"a": {"href"}, "img": {"src", "alt"}}
VOID = {"br", "hr", "img", "meta", "link", "input", "source", "area", "base", "col", "embed", "wbr"}
REQUIRED_FIELDS = ["title", "subtitle", "seo-title", "seo-description", "topics", "cover-alt"]
COVER_URLS = {
    "unsplash": "https://unsplash.com/s/photos/{}",
    "pexels": "https://www.pexels.com/search/{}/",
    "pixabay": "https://pixabay.com/images/search/{}/",
}


def norm(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


class Parser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[tuple[str, dict]] = []
        self.errors: list[str] = []
        self.meta_count = 0
        self.post_count = 0
        self.fields: dict[str, str] = {}
        self.field_stack: list[str] = []
        self.topics: list[str] = []
        self.phrases: list[str] = []
        self.cover_links: list[tuple[str, str]] = []  # (site, href) per phrase order
        self.body_elems: list[str] = []  # top-level body element order
        self.body_text: list[str] = []
        self.h1_count = 0
        self.title_text: str | None = None
        self._in_h1 = False
        self._li_text: list[str] | None = None
        self._phrase_text: list[str] | None = None

    # helpers
    def in_tag(self, name: str, id_: str | None = None) -> bool:
        return any(t == name and (id_ is None or a.get("id") == id_) for t, a in self.stack)

    @property
    def in_post(self) -> bool:
        return self.in_tag("article", "post")

    @property
    def in_meta(self) -> bool:
        return self.in_tag("section", "meta")

    def handle_starttag(self, tag, attrs_list):
        attrs = {k: (v or "") for k, v in attrs_list}
        if tag in ("script", "iframe", "link", "object", "embed"):
            self.errors.append(f"<{tag}> is not allowed anywhere in the file")
        for k in attrs:
            if k.lower().startswith("on"):
                self.errors.append(f"event handler attribute '{k}' on <{tag}>")
        if tag == "section" and attrs.get("id") == "meta":
            self.meta_count += 1
        if tag == "article" and attrs.get("id") == "post":
            self.post_count += 1
            if self.post_count == 1:
                self.stack.append((tag, attrs))
                return
        if self.in_post:
            if tag not in BODY_TAGS:
                self.errors.append(f"<{tag}> is not allowed in the article body")
            extra = set(attrs) - BODY_ATTRS.get(tag, set())
            if extra:
                self.errors.append(f"attribute(s) {sorted(extra)} not allowed on <{tag}> in the article body")
            if tag == "a" and not attrs.get("href", "").startswith(("https://", "http://")):
                self.errors.append(f"link href must be an absolute URL: {attrs.get('href')!r}")
            if tag == "img" and ("src" not in attrs or "alt" not in attrs):
                self.errors.append("<img> in the body needs both src and alt")
            if tag in ("ul", "ol") and (self.in_tag("ul") or self.in_tag("ol")) and self._list_depth_in_post() >= 1:
                self.errors.append("nested lists are not allowed in the article body")
            if self.stack and self.stack[-1][0] == "article":
                self.body_elems.append(tag)
            if tag == "h1":
                self.h1_count += 1
                if self.title_text is None:
                    self.title_text = ""
                    self._in_h1 = True
        if self.in_meta:
            field = attrs.get("data-field")
            if field:
                self.field_stack.append(field)
                self.fields.setdefault(field, "")
            if tag == "li" and self.field_stack and self.field_stack[-1] == "topics":
                self._li_text = []
            if tag == "span" and field == "phrase":
                self._phrase_text = []
            if tag == "a" and attrs.get("data-site"):
                self.cover_links.append((attrs["data-site"], attrs.get("href", "")))
        if tag not in VOID:
            self.stack.append((tag, attrs))

    def _list_depth_in_post(self) -> int:
        depth = 0
        inside = False
        for t, a in self.stack:
            if t == "article" and a.get("id") == "post":
                inside = True
            elif inside and t in ("ul", "ol"):
                depth += 1
        return depth

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # pop to the matching tag (tolerant of sloppy nesting)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                name, attrs = self.stack[i]
                del self.stack[i:]
                break
        else:
            return
        if tag == "h1":
            self._in_h1 = False
        if self.in_meta or (tag == "section" and attrs.get("id") == "meta"):
            if attrs.get("data-field") and self.field_stack:
                self.field_stack.pop()
            if tag == "li" and self._li_text is not None:
                self.topics.append(norm("".join(self._li_text)))
                self._li_text = None
            if tag == "span" and self._phrase_text is not None:
                self.phrases.append(norm("".join(self._phrase_text)))
                self._phrase_text = None

    def handle_data(self, data):
        if self.in_meta and self.field_stack:
            for f in self.field_stack:
                self.fields[f] = self.fields.get(f, "") + data
            if self._li_text is not None:
                self._li_text.append(data)
            if self._phrase_text is not None:
                self._phrase_text.append(data)
        if self.in_post:
            self.body_text.append(data)
            if self._in_h1:
                self.title_text += data

    def handle_comment(self, data):
        if self.in_post:
            self.errors.append("HTML comments are not allowed in the article body")


def check(path: str) -> tuple[list[str], list[str]]:
    try:
        with open(path, encoding="utf-8") as fh:
            raw = fh.read()
    except (OSError, UnicodeDecodeError) as e:
        return [f"cannot read file: {e}"], []
    p = Parser()
    p.feed(raw)
    p.close()
    errors = list(p.errors)
    info: list[str] = []

    if not raw.lstrip().lower().startswith("<!doctype html>"):
        errors.append("file must start with <!DOCTYPE html>")
    if '<meta charset="utf-8">' not in raw.lower():
        errors.append('missing <meta charset="utf-8">')
    leftover = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", raw)))
    if leftover:
        errors.append(f"unfilled template placeholders: {', '.join(leftover)}")
    for m in re.finditer(r"<style[^>]*>(.*?)</style>", raw, re.S | re.I):
        if re.search(r"@import|url\s*\(", m.group(1), re.I):
            errors.append("inline CSS must not load external resources (@import or url())")

    if p.meta_count != 1:
        errors.append(f'expected exactly one <section id="meta">, found {p.meta_count}')
    if p.post_count != 1:
        errors.append(f'expected exactly one <article id="post">, found {p.post_count}')

    # metadata
    f = {k: norm(v) for k, v in p.fields.items()}
    for name in REQUIRED_FIELDS:
        if not f.get(name):
            errors.append(f"metadata field '{name}' is missing or empty")
    seo_t = f.get("seo-title", "")
    if seo_t and len(seo_t) > 60:
        errors.append(f"SEO title is {len(seo_t)} characters (max 60)")
    seo_d = f.get("seo-description", "")
    if seo_d and not 140 <= len(seo_d) <= 156:
        errors.append(f"SEO description is {len(seo_d)} characters (must be 140–156)")
    topics = [t for t in p.topics if t]
    if not 1 <= len(topics) <= 5:
        errors.append(f"expected 1–5 topics, found {len(topics)}")
    if not 1 <= len(p.phrases) <= 3:
        errors.append(f"expected 1–3 cover search phrases, found {len(p.phrases)}")
    links = iter(p.cover_links)
    for phrase in p.phrases:
        for site, pattern in COVER_URLS.items():
            got = next(links, (None, None))
            want = pattern.format(quote(phrase))
            if got != (site, want):
                errors.append(f"cover link for '{phrase}' on {site}: expected {want}, got {got[1]}")

    # body
    if p.body_elems[:1] != ["h1"]:
        errors.append(f"article body must start with <h1> (title), found {p.body_elems[:1]}")
    if f.get("title") and p.title_text is not None and norm(p.title_text) != f["title"]:
        errors.append("title in metadata does not match the article's <h1>")
    if p.h1_count != 1:
        errors.append(f"article body must have exactly one <h1>, found {p.h1_count}")

    body = norm(" ".join(p.body_text))
    words = len(body.split())
    todos = len(re.findall(r"\[TODO\b", body))
    m = re.search(r"([\d,]+)\s+words", f.get("notes", ""))
    if m and "estimated" not in f.get("notes", "").lower():
        stated = int(m.group(1).replace(",", ""))
        if abs(stated - words) > max(25, words * 0.05):
            errors.append(f"Draft notes say {stated} words but the body has {words}: use the measured count")
    info.append(f"{words} words in body, {todos} [TODO] marker(s)")
    return errors, info


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__.strip())
        return 2
    failed = 0
    for path in argv:
        errors, info = check(path)
        status = "FAIL" if errors else "PASS"
        print(f"{status} {path}" + (f"  ({'; '.join(info)})" if info else ""))
        for e in errors:
            print(f"  - {e}")
        failed += bool(errors)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
