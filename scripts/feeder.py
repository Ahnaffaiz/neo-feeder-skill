#!/usr/bin/env python3
"""Probe satu instalasi Neo Feeder. Satu panggilan nyata lebih akurat daripada menebak.

Konfigurasi lewat environment:
    FEEDER_URL=https://host/ws/sandbox2.php   # selalu sandbox untuk eksplorasi
    FEEDER_USER=...  FEEDER_PASS=...

Perintah:
    python3 feeder.py ping                      cek koneksi + GetProfilPT
    python3 feeder.py call <Act> ['<json>']     panggil aksi apa pun
    python3 feeder.py dict <Act>                skema request/response aksi
    python3 feeder.py exists <Act> [<Act>...]   ada / tidak ada (lewat GetDictionary)
    python3 feeder.py catalog                   daftar aksi dari halaman dokumentasi instalasi
    python3 feeder.py page <Act> [filter]       ambil SEMUA halaman dengan paginasi benar

Timeout dipasang pada setiap request: aksi tak dikenal tidak menjawab sama sekali.
"""
import json, os, sys, time, urllib.request, urllib.error, re

URL = os.environ.get("FEEDER_URL", "")
USER = os.environ.get("FEEDER_USER", "")
PASS = os.environ.get("FEEDER_PASS", "")
UA = "Mozilla/5.0 (compatible; feeder-probe)"
TIMEOUT = int(os.environ.get("FEEDER_TIMEOUT", "30"))
_token = None


def post(payload, timeout=None):
    req = urllib.request.Request(
        URL, data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json", "Accept": "application/json", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout or TIMEOUT) as r:
        raw = r.read().decode("utf-8", "replace")
    try:
        out = json.loads(raw)
    except ValueError:
        return {"error_code": "NONJSON", "error_desc": raw[:400]}
    if isinstance(out, dict) and "error_code" in out:
        try:
            out["error_code"] = int(out["error_code"])   # bisa datang sebagai string
        except (TypeError, ValueError):
            pass
    return out


def token(force=False):
    global _token
    if _token and not force:
        return _token
    r = post({"act": "GetToken", "username": USER, "password": PASS})
    _token = (r.get("data") or {}).get("token")
    if not _token:
        sys.exit("GetToken gagal: " + json.dumps(r)[:300])
    return _token


def call(act, extra=None, retried=False):
    body = {"act": act, "token": token()}
    body.update(extra or {})
    try:
        r = post(body)
    except urllib.error.HTTPError as e:
        return {"error_code": "HTTP" + str(e.code), "error_desc": e.reason}
    except Exception as e:                       # timeout = aksi tak dikenal, hampir selalu
        return {"error_code": "TIMEOUT",
                "error_desc": f"{type(e).__name__}: {e}. Aksi tak dikenal tidak pernah menjawab — "
                              f"periksa namanya dengan: feeder.py exists {act}"}
    if r.get("error_code") == 105 and not retried:
        token(force=True)
        return call(act, extra, True)
    return r


def page(act, flt="", size=500, cap=200):
    """Paginasi benar: berhenti saat satu halaman < limit. Gagal satu halaman = gagal semua."""
    rows, off = [], 0
    for _ in range(cap):
        r = call(act, {"filter": flt, "order": "", "limit": size, "offset": off})
        if r.get("error_code") != 0:
            raise SystemExit(f"{act} gagal di offset {off}: {r.get('error_code')} {r.get('error_desc')}")
        batch = r.get("data") or []
        rows += batch
        if len(batch) < size:
            return rows
        off += size
    raise SystemExit(f"{act} melebihi {cap} halaman — persempit filter.")


def main():
    if not URL:
        sys.exit("Set FEEDER_URL, FEEDER_USER, FEEDER_PASS.")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "ping"
    if cmd == "ping":
        print(json.dumps(call("GetProfilPT"), ensure_ascii=False, indent=1)[:2000])
    elif cmd == "call":
        extra = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        print(json.dumps(call(sys.argv[2], extra), ensure_ascii=False, indent=1)[:8000])
    elif cmd == "dict":
        print(json.dumps(call("GetDictionary", {"fungsi": sys.argv[2]}), ensure_ascii=False, indent=1)[:8000])
    elif cmd == "exists":
        for a in sys.argv[2:]:
            r = call("GetDictionary", {"fungsi": a})
            ok = r.get("error_code") == 0
            print(f"{a:48s} {'ADA' if ok else 'TIDAK ADA di kamus (' + str(r.get('error_code')) + ')'}")
    elif cmd == "catalog":
        doc = re.sub(r"/ws/[^/]+$", "/ws/", URL) + URL.rsplit("/", 1)[-1]
        req = urllib.request.Request(doc, headers={"User-Agent": UA})
        html = urllib.request.urlopen(req, timeout=TIMEOUT).read().decode("utf-8", "replace")
        text = re.sub(r"<[^>]+>", "\n", re.sub(r"<script.*?</script>", "", html, flags=re.S))
        acts = [m.group(1) for line in text.split("\n")
                for m in [re.match(r"^\s*([A-Za-z][A-Za-z0-9]*):\s*\S", line)] if m]
        print("\n".join(acts)); print(f"\n{len(acts)} aksi.", file=sys.stderr)
    elif cmd == "page":
        rows = page(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
        print(f"{len(rows)} baris", file=sys.stderr)
        print(json.dumps(rows[:3], ensure_ascii=False, indent=1))
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
