from my_first.safe_names import safe_filename, slugify


def test_slugification_and_safe_name() -> None:
    assert slugify("Résumé: Mon Fichier 2026!") == "resume-mon-fichier-2026"
    assert safe_filename("Résumé: Mon Fichier 2026!") == "resume-mon-fichier-2026.md"
