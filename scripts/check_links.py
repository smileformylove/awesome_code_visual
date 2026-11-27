#!/usr/bin/env python3
"""Check HTTP(S) links in Markdown files.

This is intentionally conservative: a URL is reported for manual review when a
server blocks HEAD or requires a browser. A successful response only means the
URL resolved at check time; it does not validate a paper's claims.
"""

from __future__ import annotations

import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

URL_RE = re.compile(r"https?://[^\s)\\\">]+")


def extract(paths: list[str]) -> list[str]:
    urls: set[str] = set()
    for raw in paths:
        path = Path(raw)
        for text in ([path.read_text(encoding="utf-8")] if path.is_file() else []):
            for url in URL_RE.findall(text):
                urls.add(url.rstrip(".,;:"))
    return sorted(urls)


def check(url: str) -> tuple[str, str]:
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131 Safari/537.36"
    }
    for method in ("GET", "HEAD"):
        try:
            request = Request(url, method=method, headers=headers)
            with urlopen(request, timeout=10) as response:
                return str(response.status), response.geturl()
        except HTTPError as exc:
            if method == "GET":
                return f"HTTP {exc.code}", url
        except (URLError, TimeoutError, OSError) as exc:
            if method == "GET":
                return type(exc).__name__, url
    return "unknown", url


def main(argv: list[str]) -> int:
    paths = argv[1:] or ["README.md"]
    urls = extract(paths)
    failed = 0
    print(f"Checking {len(urls)} unique URLs")
    results: dict[str, tuple[str, str]] = {}
    with ThreadPoolExecutor(max_workers=12) as pool:
        futures = {pool.submit(check, url): url for url in urls}
        for future in as_completed(futures):
            results[futures[future]] = future.result()
    for index, url in enumerate(urls, 1):
        status, final_url = results[url]
        ok = status.isdigit() and 200 <= int(status) < 400
        print(f"[{index:03d}/{len(urls):03d}] {'OK' if ok else 'CHECK'} {status:>10} {url}")
        failed += not ok
    print(f"\n{len(urls) - failed} resolved; {failed} need manual review.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
