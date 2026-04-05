# my-first

Utilitaires Python pour parser une liste d'URLs, extraire du contenu HTML, générer un `merged.md` puis un PDF minimal.

## Tests

```bash
pytest
```

La suite couvre notamment:

- parsing de liste d'URLs;
- déduplication d'URLs;
- slugification / nommage de fichiers sûrs;
- génération de `merged.md`;
- smoke test de génération PDF;
- extraction HTML depuis des fixtures locales (sans accès réseau réel).

## Réseau mockable

Le réseau est isolé derrière l'interface `HttpClient` (`src/my_first/network.py`).
Les tests injectent un `FakeHttpClient` pour éviter tout accès externe.

## Limites des tests d'intégration réseau

- Les tests ne couvrent pas les comportements HTTP réels (latence, erreurs TLS, redirections complexes, rate limiting).
- Dans les environnements locaux/CI sans internet, ces scénarios ne sont pas exécutables de façon fiable.
- Recommandation: ajouter une suite d'intégration optionnelle (marquée `@pytest.mark.integration`) exécutée uniquement sur un environnement contrôlé avec accès réseau.
