"""Réseau isolé derrière des interfaces mockables."""

from dataclasses import dataclass
from typing import Protocol
from urllib.request import urlopen


@dataclass(frozen=True)
class HttpResponse:
    url: str
    status_code: int
    text: str


class HttpClient(Protocol):
    """Interface HTTP injectable pour faciliter les tests."""

    def get(self, url: str, timeout: float = 10.0) -> HttpResponse:
        """Retourne la réponse HTTP brute."""


class UrllibHttpClient:
    """Implémentation par défaut utilisant urllib."""

    def get(self, url: str, timeout: float = 10.0) -> HttpResponse:
        with urlopen(url, timeout=timeout) as response:  # nosec B310
            charset = response.headers.get_content_charset() or "utf-8"
            text = response.read().decode(charset, errors="replace")
            return HttpResponse(
                url=url,
                status_code=response.getcode() or 200,
                text=text,
            )
