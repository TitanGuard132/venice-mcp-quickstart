#!/usr/bin/env python3
"""Zero-dependency Venice AI OpenAI-compatible API connectivity & model verifier."""
import json
import os
import sys
import urllib.error
import urllib.request

BASE_URL = os.environ.get("VENICE_BASE_URL", "https://api.venice.ai/api/v1").rstrip("/")
API_KEY = os.environ.get("VENICE_API_KEY", "").strip()


def main() -> int:
    if not API_KEY:
        print("ERROR: Set VENICE_API_KEY environment variable first.", file=sys.stderr)
        return 1

    req = urllib.request.Request(
        f"{BASE_URL}/models",
        headers={
            "Authorization": f"Bearer {API_KEY}",
            "Accept": "application/json",
            "User-Agent": "venice-mcp-quickstart/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        print(f"HTTP ERROR {exc.code}: {exc.reason}", file=sys.stderr)
        return 2
    except Exception as exc:
        print(f"CONNECTION ERROR: {exc}", file=sys.stderr)
        return 3

    models = payload.get("data", [])
    print(f"OK: Connected to {BASE_URL} — {len(models)} models available.")
    for item in models[:10]:
        print(f" - {item.get('id')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())