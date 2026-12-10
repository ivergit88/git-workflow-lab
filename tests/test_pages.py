from html.parser import HTMLParser
from pathlib import Path
import unittest


DOCS = Path(__file__).resolve().parents[1] / "docs"


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


class PagesTest(unittest.TestCase):
    def setUp(self):
        self.page = PageParser()
        self.page.feed((DOCS / "index.html").read_text(encoding="utf-8"))

    def test_page_structure(self):
        tags = self.page.tags
        self.assertIn(("html", {"lang": "ru"}), tags)
        self.assertEqual(sum(tag == "h1" for tag, _ in tags), 1)
        self.assertIn(("meta", {"name": "viewport", "content": "width=device-width, initial-scale=1"}), tags)

    def test_stylesheet_exists(self):
        styles = [attrs["href"] for tag, attrs in self.page.tags
                  if tag == "link" and attrs.get("rel") == "stylesheet"]
        self.assertEqual(styles, ["style.css"])
        self.assertTrue((DOCS / styles[0]).stat().st_size)

    def test_repository_link(self):
        links = [attrs["href"] for tag, attrs in self.page.tags if tag == "a"]
        self.assertIn("https://github.com/ivergit88/git-workflow-lab", links)
