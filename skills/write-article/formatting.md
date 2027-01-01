# Formatting Rules

The article body (`<article id="post">`) is copied from a browser and pasted into a rich-text blog editor. Editors keep a small common set of elements and drop or mangle the rest. Write the body with only the elements below, so it pastes cleanly into as many editors as possible.

## Allowed in the body

| Element | Use for | Notes |
|---|---|---|
| `h1` | The title | Exactly one, and it must be the first element. |
| `p` | Every paragraph | Many editors drop a pasted subtitle, so the subtitle lives only in the metadata block. |
| `h2` | Section headings | The main heading level in most editors. |
| `h3` | Sub-section headings | Don't go deeper. |
| `strong`, `em` | Emphasis | No other inline styling. |
| `a` | Links | `href` only, absolute `https://` URLs. |
| `ul`, `ol`, `li` | Lists | Keep lists one level deep; many editors flatten nested lists. |
| `blockquote` | Quotes and callouts | Plain text inside, optionally with `strong` or `em`. |
| `pre` + `code` | Code blocks | `<pre><code>…</code></pre>`. Escape `<`, `>`, and `&`. No syntax-highlighting markup. |
| `code` | Inline code | Inside `p` or `li`. |
| `hr` | Section break | Editors render it as their own separator. |
| `figure`, `img` | Images the author supplied | `<figure><img src alt></figure>`. `img` needs `src` and `alt`. Never invent image URLs. |
| `br` | Rare forced line breaks | Prefer separate paragraphs. |

Allowed attributes in the body: `href` on `a`, and `src` and `alt` on `img`. Nothing else: no `class`, `style`, or `id`.

## Not allowed in the body

- `table`: many blog editors have no tables. Use a list, or a code block for aligned data.
- `h4`, `h5`, `h6`: use `h3` or bold text.
- `div`, `span`, and any `style` or `class` attribute: editors drop them, and they hide structural mistakes.
- `iframe`, `script`, `video`, `audio`, and embeds: the author adds embeds by hand after pasting (usually by pasting the link on its own line).
- `figcaption`: pasted captions are often dropped. List each caption in the metadata "Draft notes" so the author can type it in.
- A subtitle paragraph after the title: often dropped on paste. The subtitle goes in the metadata only.
- Nested lists, footnotes, and HTML comments.

## Outside the body

- The `<section id="meta">` block is for the author only. It is never pasted.
- Verified by a paste test (2026-12-18): everything in the allowed table survived; the subtitle and `figcaption` did not, hence the rules above.
- The document must be self-contained: inline `<style>` only, with no `<script>`, `<link>`, `@import`, `url(…)`, or web fonts.
- No `{{PLACEHOLDER}}` may remain in the final file.
