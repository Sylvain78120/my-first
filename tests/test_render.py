from pathlib import Path

from my_first.render import generate_pdf


def test_pdf_smoke(tmp_path: Path) -> None:
    output = tmp_path / "merged.pdf"
    generate_pdf("# merged\n\nBonjour", output)

    assert output.exists()
    assert output.read_bytes().startswith(b"%PDF")
