from pathlib import Path

from my_first.parser import extract_text, extract_title


def test_extraction_from_local_fixture(fixtures_dir: Path) -> None:
    html = (fixtures_dir / "article_one.html").read_text(encoding="utf-8")

    assert extract_title(html) == "Premier Article"
    text = extract_text(html)
    assert "Hello world" in text
    assert "Contenu local de test." in text
