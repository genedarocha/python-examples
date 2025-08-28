from __future__ import annotations
import re
import requests
from bs4 import BeautifulSoup


def fetch_text_from_url(url: str, timeout: int = 10) -> str:
    try:
        resp = requests.get(url, timeout=timeout, headers={"User-Agent": "Mozilla/5.0"})
        resp.raise_for_status()
        html = resp.text
        soup = BeautifulSoup(html, "lxml")
        # remove scripts/styles
        for tag in soup(["script", "style", "noscript"]):
            tag.decompose()
        text = soup.get_text(separator="\n", strip=True)
        text = re.sub(r"\n{2,}", "\n", text)
        return text[:20000]  # limit to 20k chars
    except Exception as e:
        return f"[fetch failed for {url}] {e}"

