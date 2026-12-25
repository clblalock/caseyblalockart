"""Audit a generated Pages directory without requesting external resources."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

import yaml

if __package__:
    from . import constants
else:
    import constants


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.refs = []
        self.ids = set()
        self.headings = 0
        self.feed(path.read_text())
        if self.headings != 1:
            raise ValueError(f"{path} needs one h1")

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if tag == "h1":
            self.headings += 1
        if "id" in data:
            if data["id"] in self.ids:
                raise ValueError(f"Duplicate ID in {self.path}")
            self.ids.add(data["id"])
        if tag == "img" and ("alt" not in data or not data.get("src")):
            raise ValueError(f"Image missing src or alt in {self.path}")
        if "srcset" in data:
            raise ValueError(f"Review srcset candidates before extending audit in {self.path}")
        for attr in ("href", "src"):
            if attr in data:
                self.refs.append((tag, data[attr]))


def audit(root, base):
    pages = {path: Page(path) for path in root.rglob("*.html")}
    if root / "index.html" not in pages or not (root / "robots.txt").is_file():
        raise ValueError("Missing home page or robots.txt")
    for path in root.rglob("*"):
        if path.is_symlink() or (path.is_file() and path not in pages and
                path != root / "robots.txt" and not path.is_relative_to(root / "assets")):
            raise ValueError(f"Unexpected output {path}")
    prefix = base.rstrip("/") + "/"
    for path, page in pages.items():
        for tag, ref in page.refs:
            if not ref:
                raise ValueError(f"Empty URL in {path}")
            url = urlsplit(urljoin(prefix + str(path.relative_to(root)), ref))
            if url.scheme or url.netloc:
                if tag == "a" and url.scheme in ("https", "http", "mailto", "tel"):
                    continue
                raise ValueError(f"Unexpected external asset or protocol in {path}: {ref}")
            if not url.path.startswith(prefix):
                raise ValueError(f"Link outside base path in {path}: {ref}")
            target = (root / unquote(url.path[len(prefix):])).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(root) or not target.is_file():
                raise ValueError(f"Broken link in {path}: {ref}")
            if tag == "img" and not target.is_relative_to(root / "assets"):
                raise ValueError(f"Unexpected image location in {path}: {ref}")
            if url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                raise ValueError(f"Missing fragment in {path}: {ref}")
    print(f"Checked {len(pages)} pages, {sum(len(p.refs) for p in pages.values())} references")


if __name__ == "__main__":
    options = constants.parse_audit_args()
    base = yaml.safe_load((constants.REPO_ROOT / "_config.yml").read_text()).get("baseurl", "")
    audit(options.directory.resolve(), base)
