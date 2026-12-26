"""Read-only Onshape REST API client (stdlib only) for Team 3658.

Endpoints and auth follow Onshape's official docs and OpenAPI spec (read 2026-12-26):
- Request signature auth: https://onshape-public.github.io/docs/auth/apikeys/
- OpenAPI: https://cad.onshape.com/api/openapi (server https://cad.onshape.com/api/v17)

Keys come from ONSHAPE_ACCESS_KEY / ONSHAPE_SECRET_KEY: the process environment first, then (on
Windows) the user's registry environment, so keys set with `setx` work without restarting the app.
Keys are never printed, logged or written anywhere. Only GET requests are allowed: this client
can't change or delete anything in Onshape.

Usage:
  python onshape_client.py whoami
  python onshape_client.py docs [search text]
  python onshape_client.py mass <Onshape Part Studio URL>
Each call counts toward the account's annual API call limit, so call sparingly.
"""
from __future__ import annotations

import base64
import email.utils
import hashlib
import hmac
import json
import os
import re
import secrets
import string
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://cad.onshape.com/api/v17"
_URL_RE = re.compile(r"/documents/(?P<did>[0-9a-f]{24})/(?P<wvm>[wvm])/(?P<wvmid>[0-9a-f]{24})/e/(?P<eid>[0-9a-f]{24})")


class OnshapeError(RuntimeError):
    pass


def _key(name: str) -> str | None:
    val = os.environ.get(name)
    if val:
        return val
    if sys.platform == "win32":
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
                return winreg.QueryValueEx(k, name)[0] or None
        except OSError:
            return None
    return None


def load_keys() -> tuple[str, str]:
    access, secret = _key("ONSHAPE_ACCESS_KEY"), _key("ONSHAPE_SECRET_KEY")
    if not access or not secret:
        raise OnshapeError("ONSHAPE_ACCESS_KEY and ONSHAPE_SECRET_KEY are not set (see frc-cad references/onshape-setup.md)")
    return access, secret


def parse_url(url: str) -> dict:
    """Split an Onshape document URL into did, wvm (w/v/m), wvmid and eid."""
    m = _URL_RE.search(url)
    if not m:
        raise OnshapeError("not an Onshape element URL: expected .../documents/<did>/w/<wid>/e/<eid>")
    return m.groupdict()


def sign(method: str, url: str, nonce: str, date: str, content_type: str, access: str, secret: str) -> str:
    """Authorization header value per Onshape's request-signature algorithm."""
    u = urllib.parse.urlsplit(url)
    msg = (f"{method}\n{nonce}\n{date}\n{content_type}\n{u.path}\n{u.query}\n").lower()
    digest = hmac.new(secret.encode(), msg.encode(), hashlib.sha256).digest()
    return f"On {access}:HmacSHA256:{base64.b64encode(digest).decode()}"


def _nonce(n: int = 25) -> str:
    return "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(n))


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def get(path: str, query: dict | None = None, keys: tuple[str, str] | None = None, _hops: int = 0) -> dict:
    access, secret = keys or load_keys()
    url = path if path.startswith("http") else BASE + path
    if query:
        url += ("&" if "?" in url else "?") + urllib.parse.urlencode({k: v for k, v in query.items() if v is not None}, doseq=True)
    ctype = "application/json"
    nonce, date = _nonce(), email.utils.formatdate(usegmt=True)
    req = urllib.request.Request(url, method="GET", headers={
        "Date": date, "On-Nonce": nonce, "Content-Type": ctype, "Accept": "application/json",
        "Authorization": sign("GET", url, nonce, date, ctype, access, secret)})
    opener = urllib.request.build_opener(_NoRedirect)
    try:
        with opener.open(req, timeout=60) as r:
            return json.loads(r.read().decode() or "{}")
    except urllib.error.HTTPError as e:
        # 307s need a fresh signature for the new URL (Onshape docs, "Redirects")
        if e.code in (301, 302, 307, 308) and e.headers.get("Location") and _hops < 3:
            return get(e.headers["Location"], None, (access, secret), _hops + 1)
        hint = {401: "keys rejected or expired", 403: "key lacks the scope or document access",
                404: "not found or not shared with this account", 429: "rate or annual call limit reached"}.get(e.code, "")
        raise OnshapeError(f"HTTP {e.code} {hint}".strip()) from None


def whoami() -> dict:
    info = get("/users/sessioninfo")
    return {"name": info.get("name"), "id": info.get("id")}


def documents(q: str | None = None, limit: int = 20) -> list[dict]:
    res = get("/documents", {"q": q, "limit": limit})
    return [{"name": d.get("name"), "id": d.get("id"), "modified": d.get("modifiedAt")} for d in res.get("items", [])]


def part_studio_mass(url: str) -> dict:
    p = parse_url(url)
    return get(f"/partstudios/d/{p['did']}/{p['wvm']}/{p['wvmid']}/e/{p['eid']}/massproperties", {"massAsGroup": "false"})


def main(argv: list[str]) -> int:
    if not argv or argv[0] not in ("whoami", "docs", "mass"):
        print(__doc__)
        return 2
    try:
        if argv[0] == "whoami":
            out = whoami()
        elif argv[0] == "docs":
            out = documents(" ".join(argv[1:]) or None)
        else:
            out = part_studio_mass(argv[1])
    except OnshapeError as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
