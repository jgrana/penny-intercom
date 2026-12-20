"""How this client identifies itself to each Hik-Connect-based cloud.

Rebranded clouds run the same API but look accounts up per brand, so signing in with
Hik-Connect's identity gets "user does not exist" (meta code 1226) there.
"""

from __future__ import annotations

from urllib.parse import urlsplit

HIK_CONNECT = {"clientType": "55"}

# Domain -> request headers. LTS values are the ones its own web client sends.
_BRANDS = {
    "ltspartnerconnect.com": {
        "clientType": "522",
        "customno": "3000022",
        "clientSource": "14",
        "appId": "LTS-Connect-Portal",
    },
}


def is_rebranded(base_url: str) -> bool:
    """Whether ``base_url`` is another brand's cloud rather than Hik-Connect's own."""
    return brand_headers(base_url) != HIK_CONNECT


def brand_headers(base_url: str) -> dict[str, str]:
    """Identity headers for the cloud behind ``base_url``."""
    host = (urlsplit(base_url).hostname or "").lower()
    for domain, headers in _BRANDS.items():
        if host == domain or host.endswith(f".{domain}"):
            return dict(headers)
    return dict(HIK_CONNECT)
