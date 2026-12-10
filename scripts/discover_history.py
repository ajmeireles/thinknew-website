#!/usr/bin/env python3
"""Discover historical Thinknew homepage captures and optionally retrieve original HTML.
No Git mutation, no execution of retrieved content. Python 3 standard library only."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen

HOSTS = {"thinknew.pt", "www.thinknew.pt"}
LIMIT = 10_000_000

def get(url):
    with urlopen(Request(url, headers={"User-Agent": "ThinknewHistoricalResearch/1.0"}), timeout=30) as response:
        data = response.read(LIMIT + 1)
        if len(data) > LIMIT:
            raise ValueError("Response exceeds size limit")
        return data, response.geturl(), response.status

def homepage(url):
    p = urlsplit(url)
    return p.scheme in ("http", "https") and p.hostname in HOSTS and p.path in ("", "/") and not p.query

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", required=True, type=Path, help="Local output directory outside public Git")
    parser.add_argument("--download-wayback", action="store_true", help="Download discovered homepage captures for offline review")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    records, captures, seen = [], [], set()
    for host in sorted(HOSTS):
        for source, url in [
            ("wayback", "https://web.archive.org/cdx/search/cdx?" + urlencode({"url": host + "/", "matchType": "exact", "output": "json", "fl": "timestamp,original,statuscode,mimetype,digest", "filter": "statuscode:200"})),
            ("arquivo", "https://arquivo.pt/textsearch?" + urlencode({"versionHistory": "http://" + host + "/", "maxItems": 50})),
            ("arquivo-https", "https://arquivo.pt/textsearch?" + urlencode({"versionHistory": "https://" + host + "/", "maxItems": 50})),
        ]:
            entry = {"source": source, "host": host, "query": url, "retrieved_at": datetime.now(timezone.utc).isoformat()}
            try:
                data, final, status = get(url)
                parsed = json.loads(data)
                name = source + "-" + host + ".json"
                (args.out / name).write_bytes(data)
                entry.update(status=status, file=name, sha256=hashlib.sha256(data).hexdigest())
                if source == "wayback":
                    rows = parsed[1:] if parsed else []
                    for row in rows:
                        if len(row) == 5 and row[0].isdigit() and len(row[0]) == 14 and homepage(row[1]):
                            key = (row[0], row[1])
                            if key not in seen:
                                seen.add(key)
                                captures.append({"timestamp": row[0], "original": row[1], "replay": "https://web.archive.org/web/" + row[0] + "id_/" + row[1]})
                    entry["rows"] = len(rows)
                else:
                    entry["rows"] = len(parsed.get("response_items", []))
                    entry["pagination_pending"] = bool(parsed.get("next_page"))
                print(source, host, "HTTP", status, "rows", entry["rows"])
            except Exception as exc:
                entry["error"] = str(exc)
                print(source, host, "FAILED", type(exc).__name__)
            records.append(entry)
    for capture in sorted(captures, key=lambda x: x["timestamp"]):
        print("Wayback homepage capture:", capture["timestamp"])
        if args.download_wayback:
            try:
                data, final, status = get(capture["replay"])
                if urlsplit(final).hostname != "web.archive.org":
                    raise ValueError("Unexpected replay redirect")
                name = capture["timestamp"] + "-" + urlsplit(capture["original"]).hostname + "-" + urlsplit(capture["original"]).scheme + ".html"
                (args.out / name).write_bytes(data)
                capture.update(file=name, sha256=hashlib.sha256(data).hexdigest(), status=status, final_url=final, retrieved_at=datetime.now(timezone.utc).isoformat(), validation="pending manual review")
            except Exception as exc:
                capture["error"] = str(exc)
    (args.out / "manifest.json").write_text(json.dumps({"queries": records, "captures": captures, "coverage": "homepage only; not exhaustive"}, indent=2), encoding="utf-8")
    print("Wayback homepage entries:", len(captures))
    print("Successful queries:", sum("status" in r for r in records), "/", len(records))
    return 0 if any("status" in r for r in records) else 2

if __name__ == "__main__":
    raise SystemExit(main())
