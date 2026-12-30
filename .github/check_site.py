"""Validate local site references without downloading external links."""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.links = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                self.ids.add(value)
            if key in ("href", "src"):
                self.links.append(value or "")


def check():
    pages = {path: Page(path) for path in ROOT.glob("*.html")}
    if ROOT / "index.html" not in pages:
        raise SystemExit("Missing index.html")
    stylesheet = ROOT / "style.css"
    refs = {path: page.links for path, page in pages.items()}
    refs[stylesheet] = re.findall(r"""url\(\s*['"]?([^'"()\s]+)""", stylesheet.read_text(encoding="utf-8"))
    errors = []
    for source, links in refs.items():
        for link in links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = (source.parent / unquote(url.path)).resolve() if url.path else source
            if (not link or link == "#" or ROOT not in target.parents or not target.is_file()
                    or (target in pages and url.fragment and unquote(url.fragment) not in pages[target].ids)):
                errors.append(f"{source.name} has an unresolved reference to {link!r}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Checked {len(pages)} HTML pages and {stylesheet.name}.")


if __name__ == "__main__":
    check()
