"""Tests for scripts/check_article.py. Run: python3 -m unittest discover -s tests"""
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import check_article  # noqa: E402

EXAMPLE = os.path.join(ROOT, "tests", "fixtures", "expected", "example.html")
TEMPLATE = os.path.join(ROOT, "skills", "write-article", "article-template.html")


def run_on(html: str) -> list[str]:
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as f:
        f.write(html)
    try:
        errors, _ = check_article.check(f.name)
    finally:
        os.unlink(f.name)
    return errors


class CheckArticleTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(EXAMPLE, encoding="utf-8") as f:
            cls.good = f.read()

    def assertFailsWith(self, html: str, fragment: str):
        errors = run_on(html)
        self.assertTrue(any(fragment in e for e in errors), f"expected an error containing {fragment!r}, got {errors}")

    def mutate(self, old: str, new: str) -> str:
        self.assertIn(old, self.good, f"fixture no longer contains {old!r}")
        return self.good.replace(old, new, 1)

    def test_example_passes(self):
        self.assertEqual(run_on(self.good), [])

    def test_template_has_placeholders(self):
        errors, _ = check_article.check(TEMPLATE)
        self.assertTrue(any("placeholders" in e for e in errors))

    def test_missing_meta(self):
        start = self.good.index('<section id="meta">')
        end = self.good.index("</section>") + len("</section>")
        self.assertFailsWith(self.good[:start] + self.good[end:], 'section id="meta"')

    def test_missing_post(self):
        self.assertFailsWith(self.mutate('<article id="post">', "<article>"), 'article id="post"')

    def test_long_seo_title(self):
        self.assertFailsWith(
            self.mutate("5 JavaScript Console Methods Beyond console.log()", "x" * 61), "SEO title is 61")

    def test_short_seo_description(self):
        html = self.good.replace(
            check_article.norm(self.good.split('data-field="seo-description">')[1].split("</dd>")[0]), "Too short.", 1)
        self.assertFailsWith(html, "SEO description is 10")

    def test_six_topics(self):
        self.assertFailsWith(self.mutate("<li>JavaScript</li>", "<li>JavaScript</li><li>Extra</li>"), "found 6")

    def test_table_in_body(self):
        self.assertFailsWith(self.mutate("<hr>\n<p>That", "<table><tr><td>x</td></tr></table>\n<hr>\n<p>That"), "<table>")

    def test_div_and_class_in_body(self):
        self.assertFailsWith(self.mutate("<h2>2. console.group()</h2>", '<div class="x"><h2>2. console.group()</h2></div>'), "<div>")

    def test_h4_in_body(self):
        self.assertFailsWith(self.mutate("<h3>A quick tip</h3>", "<h4>A quick tip</h4>"), "<h4>")

    def test_script_anywhere(self):
        self.assertFailsWith(self.mutate("</body>", "<script>alert(1)</script></body>"), "<script>")

    def test_nested_list(self):
        self.assertFailsWith(self.mutate("<li>Log as usual.</li>", "<li>Log as usual.<ul><li>deep</li></ul></li>"), "nested lists")

    def test_relative_link(self):
        self.assertFailsWith(self.mutate('href="https://developer.mozilla.org/en-US/docs/Web/API/console"', 'href="/console"'), "absolute URL")

    def test_body_must_start_with_title(self):
        self.assertFailsWith(self.mutate('<article id="post">\n<h1>', '<article id="post">\n<p>intro</p><h1>'), "must start with <h1>")

    def test_title_mismatch(self):
        self.assertFailsWith(
            self.mutate("<h1>Five Console Methods", "<h1>Six Console Methods"), "title in metadata does not match")

    def test_figcaption_rejected(self):
        self.assertFailsWith(self.mutate("console-styled-logs.png\" alt=\"Browser console showing styled log output\">",
            "console-styled-logs.png\" alt=\"Browser console showing styled log output\"><figcaption>x</figcaption>"), "<figcaption>")

    def test_bad_cover_link(self):
        self.assertFailsWith(self.mutate("https://unsplash.com/s/photos/developer%20debugging%20code", "https://example.com"), "cover link")

    def test_wrong_word_count_in_notes(self):
        self.assertFailsWith(self.mutate("240 words", "900 words"), "use the measured count")

    def test_estimated_word_count_allowed(self):
        self.assertEqual(run_on(self.mutate("240 words", "~900 words (estimated, not measured)")), [])

    def test_external_css(self):
        self.assertFailsWith(self.mutate("<style>", "<style>@import url(https://fonts.example/x.css);"), "external resources")


if __name__ == "__main__":
    unittest.main()
