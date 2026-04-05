from pathlib import Path

from my_first.pipeline import build_merged_markdown, parse_urls, unique_urls


class FakeHttpClient:
    def __init__(self, mapping: dict[str, str]) -> None:
        self.mapping = mapping
        self.called_urls: list[str] = []

    def get(self, url: str, timeout: float = 10.0):
        self.called_urls.append(url)
        html = self.mapping[url]
        return type("Resp", (), {"url": url, "status_code": 200, "text": html})()


def test_parse_url_list() -> None:
    raw = """
    https://example.org/post-1
    not-a-url

    http://example.com/hello
    ftp://example.org/no
    """

    assert parse_urls(raw) == [
        "https://example.org/post-1",
        "http://example.com/hello",
    ]


def test_deduplication() -> None:
    urls = [
        "https://example.org/a",
        "https://example.org/a/",
        "https://example.org/b",
        "https://example.org/b",
    ]
    assert unique_urls(urls) == ["https://example.org/a", "https://example.org/b"]


def test_generate_merged_markdown(fixtures_dir: Path, tmp_path: Path) -> None:
    html_one = (fixtures_dir / "article_one.html").read_text(encoding="utf-8")
    html_two = (fixtures_dir / "article_two.html").read_text(encoding="utf-8")

    client = FakeHttpClient(
        {
            "https://example.org/one": html_one,
            "https://example.org/two": html_two,
        }
    )

    out = build_merged_markdown(
        ["https://example.org/one", "https://example.org/two"],
        client=client,
        output_path=tmp_path / "merged.md",
    )

    content = out.read_text(encoding="utf-8")
    assert "# merged" in content
    assert "## Premier Article" in content
    assert "## Deuxieme Article" in content
    assert "Source: https://example.org/one" in content
    assert client.called_urls == ["https://example.org/one", "https://example.org/two"]
