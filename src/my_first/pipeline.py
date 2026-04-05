"""Pipeline pour parser URLs, dédupliquer et produire merged.md."""

from pathlib import Path
from urllib.parse import urlparse

from .network import HttpClient
from .parser import extract_text, extract_title


def parse_urls(raw: str) -> list[str]:
    urls: list[str] = []
    for line in raw.splitlines():
        cleaned = line.strip()
        if not cleaned:
            continue
        parsed = urlparse(cleaned)
        if parsed.scheme in {"http", "https"} and parsed.netloc:
            urls.append(cleaned)
    return urls


def unique_urls(urls: list[str]) -> list[str]:
    seen: set[str] = set()
    output: list[str] = []
    for url in urls:
        key = url.rstrip("/")
        if key in seen:
            continue
        seen.add(key)
        output.append(url)
    return output


def build_merged_markdown(urls: list[str], client: HttpClient, output_path: Path) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    sections: list[str] = []
    for url in unique_urls(urls):
        response = client.get(url)
        title = extract_title(response.text)
        text = extract_text(response.text)
        sections.append(f"## {title}\n\nSource: {url}\n\n{text}\n")

    merged = "# merged\n\n" + "\n---\n\n".join(sections) + "\n"
    output_path.write_text(merged, encoding="utf-8")
    return output_path
