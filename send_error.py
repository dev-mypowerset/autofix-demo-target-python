#!/usr/bin/env python3
"""
Invia un errore Python di demo all'API AutoFix.
Uso: python send_error.py <api_key> [api_url]
"""
import hashlib
import json
import sys
import traceback
import urllib.request
from datetime import UTC, datetime


def main():
    api_key = sys.argv[1] if len(sys.argv) > 1 else ""
    api_url = sys.argv[2] if len(sys.argv) > 2 else "https://d3r2y5dw4rak8m.cloudfront.net"

    # Trigger del bug reale
    try:
        from app.orders import get_discount
        get_discount({"coupon": None})
    except Exception as exc:
        tb = traceback.extract_tb(exc.__traceback__)
        frames = [
            {
                "filename": frame.filename.replace(str(__import__("pathlib").Path(__file__).parent) + "/", ""),
                "function": frame.name,
                "lineno": frame.lineno,
                "in_app": "site-packages" not in frame.filename,
            }
            for frame in tb
        ]
        fingerprint = hashlib.sha256(
            f"{type(exc).__name__}{''.join(f['filename'] + f['function'] for f in frames if f['in_app'])}".encode()
        ).hexdigest()[:16]

        payload = {
            "apiKey": api_key,
            "release": "demo-py-001",
            "environment": "production",
            "timestamp": datetime.now(UTC).isoformat(),
            "platform": "python",
            "sdk": {"name": "autofix-python-demo", "version": "0.1.0"},
            "error": {
                "type": type(exc).__name__,
                "message": str(exc),
                "stacktrace": frames,
                "fingerprint": fingerprint,
            },
            "context": {
                "py": {
                    "framework": "script",
                    "pythonVersion": sys.version.split()[0],
                }
            },
            "breadcrumbs": [],
            "tags": {"demo": "python"},
        }

        body = json.dumps(payload).encode()
        req = urllib.request.Request(
            f"{api_url}/v1/events",
            data=body,
            headers={"Content-Type": "application/json", "x-autofix-key": api_key},
            method="POST",
        )
        with urllib.request.urlopen(req) as resp:
            print(f"✓ Errore inviato: {resp.status} — fingerprint={fingerprint}")


if __name__ == "__main__":
    main()
