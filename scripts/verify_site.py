"""Validate the built portfolio's local links, images, and project pages."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

PROJECTS = ("emacs", "clubpoker", "mdopen-mode", "ansible", "indoor-farm", "cmpe146")


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.images: list[dict[str, str | None]] = []
        self.resources: list[str] = []
        self.icons: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attributes = dict(attrs)
        if tag == "a" and attributes.get("href"):
            self.links.append(attributes["href"] or "")
        elif tag == "img":
            self.images.append(attributes)
        elif tag == "link" and attributes.get("href"):
            rel = (attributes.get("rel") or "").split()
            if any(kind in rel for kind in ("stylesheet", "preload", "icon")):
                self.resources.append(attributes["href"] or "")
            if "icon" in rel:
                self.icons.append(attributes["href"] or "")
        elif tag == "script" and attributes.get("src"):
            self.resources.append(attributes["src"] or "")


def verify() -> None:
    root = Path("_site")
    pages = [root / "index.html", root / "contact.html", root / "projects/index.html"]
    pages.extend(root / "projects" / slug / "index.html" for slug in PROJECTS)
    assert len(list((root / "projects").glob("*/index.html"))) == len(PROJECTS)
    for path in pages:
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        assert page.icons == ["/favicon.ico"], (path, page.icons)
        for resource in page.resources:
            parsed = urlsplit(resource)
            if not parsed.scheme and not parsed.netloc and parsed.path.startswith("/"):
                assert (root / unquote(parsed.path.lstrip("/"))).is_file(), (path, resource)
        for image in page.images:
            assert image.get("alt") is not None, (path, image)
            source = image.get("src") or ""
            if source.startswith("/") and not source.startswith("//"):
                assert (root / unquote(urlsplit(source).path.lstrip("/"))).is_file(), (path, source)
        for link in page.links:
            parsed = urlsplit(link)
            if not parsed.netloc and not parsed.scheme and parsed.path.startswith("/"):
                target = root / unquote(parsed.path.lstrip("/"))
                assert target.is_file() or (target / "index.html").is_file(), (path, link)
        print(f"Verified {path.relative_to(root)}")
    homepage = pages[0].read_text(encoding="utf-8")
    assert all(f"/projects/{slug}/" in homepage for slug in PROJECTS)
    assert "G-C7PWLWSHB9" not in homepage


if __name__ == "__main__":
    verify()
