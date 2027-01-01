#!/usr/bin/env python3
"""Check public M3U URLs already present in the project; never discover or extract paywalled URLs."""
import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

PLAYLISTS = [
    Path("krasnal.m3u"),
    Path("plugin.video.krasnalacademy/resources/krasnal.m3u"),
]
OUT = Path("stream-status.json")
TIMEOUT = 15
MAX_BYTES = 65536
URL_RE = re.compile(r"^https?://", re.I)


def entries():
    found = {}
    for playlist in PLAYLISTS:
        if not playlist.exists():
            continue
        name = "Nieznany kanał"
        for raw in playlist.read_text(encoding="utf-8", errors="replace").splitlines():
            line = raw.strip()
            if line.startswith("#EXTINF"):
                name = line.split(",", 1)[-1].strip() or "Nieznany kanał"
            elif URL_RE.match(line):
                found.setdefault(line, {"name": name, "playlists": []})
                found[line]["playlists"].append(str(playlist))
                name = "Nieznany kanał"
    return found


def check(url):
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "KrasnalAcademy-StreamMonitor/1.0",
            "Range": "bytes=0-65535",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            data = response.read(MAX_BYTES)
            content_type = response.headers.get("Content-Type", "")
            code = response.status
            looks_like_hls = b"#EXTM3U" in data[:4096] or "mpegurl" in content_type.lower()
            return {
                "http_status": code,
                "status": "ODPOWIADA - HLS" if looks_like_hls else "ODPOWIADA - FORMAT NIEPOTWIERDZONY",
                "hls_signature": looks_like_hls,
                "content_type": content_type,
                "note": "Test HTTP nie potwierdza pełnego odtwarzania ani praw do retransmisji.",
            }
    except urllib.error.HTTPError as exc:
        return {"http_status": exc.code, "status": "NIE DZIAŁA / BLOKADA HTTP", "note": str(exc.reason)}
    except Exception as exc:
        return {"http_status": None, "status": "BŁĄD POŁĄCZENIA", "note": str(exc)[:240]}


def main():
    report = {
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "scope": "Wyłącznie adresy już wpisane do obu playlist projektu.",
        "warning": "Odpowiedź HTTP/HLS nie potwierdza, że transmisję można legalnie publicznie redystrybuować ani że obraz i dźwięk odtwarzają się poprawnie.",
        "streams": [],
    }
    for url, meta in entries().items():
        report["streams"].append({
            "channel": meta["name"],
            "url": url,
            "playlists": sorted(set(meta["playlists"])),
            **check(url),
        })
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Sprawdzono {len(report['streams'])} adresów. Raport: {OUT}")


if __name__ == "__main__":
    main()
