"""The host's control panel: a little web page on this PC for running the BG3-WoW server without the game client -
start and stop it, choose the party size fights are tuned for, back up, and wipe for a fresh start.

  python tools/control_panel.py        (or double-click Control-Panel.cmd) - opens http://127.0.0.1:8090

Only this PC can reach it (127.0.0.1), and every request carries a token the page got when it loaded, so a web page
somewhere else can't press its buttons. One job at a time; each job's output scrolls in the panel's log. The work
itself is tools/hostctl.py.
"""
import contextlib
import io
import json
import secrets
import threading
import time
import traceback
import webbrowser
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import hostctl

PORT = 8090
TOKEN = secrets.token_urlsafe(24)
LOG = deque(maxlen=300)
STATE = {"job": None}
LOCK = threading.Lock()


class _Tee(io.TextIOBase):
    """a job's prints, into the panel's log"""
    def write(self, s):
        for line in s.splitlines():
            if line.strip():
                LOG.append(f"{time.strftime('%H:%M:%S')}  {line.rstrip()}")
        return len(s)


def run_job(name, fn):
    with LOCK:
        if STATE["job"]:
            return False
        STATE["job"] = name

    def work():
        LOG.append(f"{time.strftime('%H:%M:%S')}  -- {name} --")
        try:
            with contextlib.redirect_stdout(_Tee()):
                fn()
        except Exception as e:                      # noqa: BLE001 - the panel shows whatever went wrong
            LOG.append(f"{time.strftime('%H:%M:%S')}  STOPPED: {e}")
            if not isinstance(e, (RuntimeError, ValueError)):
                LOG.append(traceback.format_exc().splitlines()[-1])
        finally:
            STATE["job"] = None
            LOG.append(f"{time.strftime('%H:%M:%S')}  -- {name}: finished --")
    threading.Thread(target=work, daemon=True).start()
    return True


def actions(body):
    force = bool(body.get("force"))
    realm = body.get("realm") if body.get("realm") in hostctl.REALMS else "live"
    name = hostctl.REALMS[realm]["name"]
    return {
        "start": (f"{name}: start", lambda: hostctl.start(realm)),
        "client": ("Start everything and the game", hostctl.client),
        "restart": (f"{name}: restart", lambda: hostctl.restart(realm, force)),
        "stop": (f"{name}: stop", lambda: hostctl.stop(realm, force)),
        "backup": (f"{name}: back up the characters", lambda: hostctl.backup(realm)),
        "party": (f"{name}: party size", lambda: hostctl.set_party(int(body.get("n", 0)), realm)),
        "difficulty": (f"{name}: difficulty", lambda: hostctl.set_difficulty(int(body.get("hp", 100)), int(body.get("dc", 100)),
                                                                        realm)),
        "wipe": (f"{name}: WIPE - a fresh start", lambda: hostctl.wipe(int(body["n"]) if body.get("n") else None, force, realm)),
        "restore": (f"{name}: restore a backup",
                    lambda: hostctl.restore(hostctl.BACKUPS / Path(body.get("file", "")).name, force, realm)),
    }


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _send(self, code, body, kind="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _ours(self):
        host = (self.headers.get("Host") or "").split(":")[0]
        return host in ("127.0.0.1", "localhost")

    def do_GET(self):
        if not self._ours():
            return self._send(403, "{}")
        if self.path == "/":
            page = (Path(__file__).with_name("control_panel.html").read_text(encoding="utf-8")
                    .replace("__TOKEN__", TOKEN))
            return self._send(200, page, "text/html")
        if self.headers.get("X-Token") != TOKEN:
            return self._send(403, "{}")
        if self.path == "/api/status":
            try:
                s = hostctl.status()
            except Exception as e:                  # noqa: BLE001
                s = {"error": str(e)}
            s["job"] = STATE["job"]
            s["log"] = list(LOG)
            s["backups"] = {realm: [p.name for p in hostctl.backups(realm)[:12]] for realm in hostctl.REALMS}
            return self._send(200, json.dumps(s))
        return self._send(404, "{}")

    def do_POST(self):
        if not self._ours() or self.headers.get("X-Token") != TOKEN:
            return self._send(403, "{}")
        length = int(self.headers.get("Content-Length") or 0)
        try:
            body = json.loads(self.rfile.read(length) or b"{}")
        except ValueError:
            return self._send(400, "{}")
        name = self.path.rsplit("/", 1)[-1]
        acts = actions(body)
        if name not in acts:
            return self._send(404, "{}")
        if name == "wipe" and body.get("confirm") != "WIPE":
            return self._send(400, json.dumps({"error": "type WIPE to confirm"}))
        label, fn = acts[name]
        if not run_job(label, fn):
            return self._send(409, json.dumps({"error": f"busy: {STATE['job']}"}))
        return self._send(200, json.dumps({"ok": True}))


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://127.0.0.1:{PORT}/"
    print(f"BG3-WoW control panel: {url}  (close this window to stop it)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
