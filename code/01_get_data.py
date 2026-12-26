"""Stage 1: download the raw data into data/raw/.

Existing files are kept, so results do not change when a source is updated.
Use --refresh to download everything again.

Written with Claude (Anthropic), asked for a script that downloads the raw files.
"""
import argparse
from pathlib import Path

import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id="

SOURCES = {
    "fso_energy_prices.xlsx": "https://dam-api.bfs.admin.ch/hub/api/dam/assets/37071054/master",
    "fso_cpi_detail.xlsx": "https://dam-api.bfs.admin.ch/hub/api/dam/assets/37071037/master",
    "brent_daily.csv": FRED + "DCOILBRENTEU",
    "gas_eu_monthly.csv": FRED + "PNGASEUUSDM",
    "usdchf_daily.csv": FRED + "DEXSZUS",
}


def looks_right(name, content):
    """Reject error pages: an xlsx is a zip file, a FRED csv starts with a date header."""
    if name.endswith(".xlsx"):
        return content[:2] == b"PK"
    return b"date" in content[:40].lower() and b"<html" not in content[:500].lower()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true", help="download files again")
    refresh = parser.parse_args().refresh

    RAW.mkdir(parents=True, exist_ok=True)
    failed = []
    for name, url in SOURCES.items():
        target = RAW / name
        if target.exists() and not refresh:
            print(f"kept        {name}")
            continue
        try:
            response = requests.get(url, timeout=60)
            response.raise_for_status()
            if not looks_right(name, response.content):
                raise ValueError("unexpected file content")
        except (requests.RequestException, ValueError) as error:
            failed.append(name)
            print(f"FAILED      {name}: {error}\n            get it by hand from {url}")
            continue
        target.write_bytes(response.content)
        print(f"downloaded  {name} ({len(response.content):,} bytes)")
    if failed:
        raise SystemExit(f"{len(failed)} file(s) missing: {', '.join(failed)}")


if __name__ == "__main__":
    main()
