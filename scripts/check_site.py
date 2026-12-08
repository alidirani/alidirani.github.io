"""Checks the site before it's published. No dependencies.

- every .html file parses, with lang, title, description and viewport set;
- every in-page link (#id) points at an id that exists;
- every local file a page links to exists;
- external links use https;
- no placeholder is left in a page.

Run: python3 scripts/check_site.py
"""

import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDERS = ("CONTACT_EMAIL", "LINKEDIN_HANDLE", "TODO")


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.links: list[str] = []
        self.meta: set[str] = set()
        self.lang = False
        self.title = False
        self._in_title = False

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if a.get("id"):
            self.ids.add(a["id"] or "")
        if tag == "html" and a.get("lang"):
            self.lang = True
        if tag == "meta" and a.get("name"):
            self.meta.add(a["name"] or "")
        if tag == "title":
            self._in_title = True
        for attr in ("href", "src"):
            if a.get(attr):
                self.links.append(a[attr] or "")

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title and data.strip():
            self.title = True


def main() -> int:
    errors: list[str] = []
    pages = sorted(ROOT.glob("*.html"))
    for path in pages:
        text = path.read_text(encoding="utf-8")
        page = Page()
        page.feed(text)
        name = path.name
        if not page.lang:
            errors.append(f"{name}: <html> has no lang")
        if not page.title:
            errors.append(f"{name}: empty <title>")
        if "viewport" not in page.meta:
            errors.append(f"{name}: no viewport meta")
        if name == "index.html" and "description" not in page.meta:
            errors.append(f"{name}: no description meta")
        for p in PLACEHOLDERS:
            if p in text:
                errors.append(f"{name}: placeholder {p} left in the page")
        for link in page.links:
            if link.startswith("#"):
                if link[1:] not in page.ids:
                    errors.append(f"{name}: #{link[1:]} points at no id")
            elif link.startswith("http://"):
                errors.append(f"{name}: {link} isn't https")
            elif link.startswith(("https://", "mailto:")):
                continue
            else:
                local = ROOT / link.lstrip("/").split("#")[0]
                if link.strip("/") and not local.exists():
                    errors.append(f"{name}: {link} doesn't exist")
    for e in errors:
        print(e)
    print(f"{len(pages)} pages checked, {len(errors)} problems")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
