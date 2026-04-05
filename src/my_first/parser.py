"""Extraction de contenu HTML sans couplage réseau."""

from html.parser import HTMLParser


class _BodyTextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._chunks: list[str] = []

    def handle_data(self, data: str) -> None:
        normalized = " ".join(data.split())
        if normalized:
            self._chunks.append(normalized)

    @property
    def text(self) -> str:
        return "\n".join(self._chunks)


class _TitleParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self._in_title = False
        self._title_chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() == "title":
            self._in_title = True

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "title":
            self._in_title = False

    def handle_data(self, data: str) -> None:
        if self._in_title:
            clean = " ".join(data.split())
            if clean:
                self._title_chunks.append(clean)

    @property
    def title(self) -> str:
        return " ".join(self._title_chunks)


def extract_title(html: str) -> str:
    parser = _TitleParser()
    parser.feed(html)
    return parser.title or "Untitled"


def extract_text(html: str) -> str:
    parser = _BodyTextParser()
    parser.feed(html)
    return parser.text
