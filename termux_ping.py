#!/usr/bin/env python3
"""
CyberSameer Termux test client
- NO hardcoded panel URL
- Loads config.json from connection repo on GitHub
- Pings panel → admin notification + activity log
"""
import json
import urllib.request
import ssl

CONFIG_URL = (
    "https://raw.githubusercontent.com/"
    "CyberSameerTech/CyberSameer-ALL-APIS-CINECTION/main/config.json"
)

def load_config():
    ctx = ssl.create_default_context()
    req = urllib.request.Request(CONFIG_URL, headers={"User-Agent": "CyberSameer-Termux/1.0"})
    with urllib.request.urlopen(req, context=ctx, timeout=25) as r:
        return json.loads(r.read().decode())

def main():
    print("[1] Loading config from connection repo...")
    cfg = load_config()
    base = (cfg.get("baseUrl") or "").rstrip("/")
    if not base:
        print("ERROR: baseUrl missing in config.json")
        return
    print("    baseUrl =", base)

    ping_path = "/api/v1/client-ping"
    url = base + ping_path
    body = {
        "source": "termux",
        "message": "Hello from Termux — config repo connected",
        "device": "termux-device",
        "packageName": "com.cybersameer.termux.test"
    }
    data = json.dumps(body).encode()
    req = urllib.request.Request(
        url,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "User-Agent": "CyberSameer-Termux/1.0"
        }
    )
    print("[2] POST", url)
    ctx = ssl.create_default_context()
    with urllib.request.urlopen(req, context=ctx, timeout=30) as r:
        resp = json.loads(r.read().decode())
    print("[3] Response:")
    print(json.dumps(resp, indent=2))
    if resp.get("ok"):
        print("\nOK — Panel me notification / activity check karo.")
    else:
        print("\nFailed — panel deploy / URL check karo.")

if __name__ == "__main__":
    main()
