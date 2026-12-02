"""Serves the friend update (C:/dev/bg3-wow-friend/updates: manifest.json and files/) to friends' launchers on the
home network, port 8087 (opened to the local subnet by scripts/open-firewall.ps1). Started by scripts/start.ps1 under
pythonw (no console), so request logs go to server/logs/update-server.log. Exact files only, no folder listings.
"""
import functools
import http.server
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hostenv  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
UPD = hostenv.FRIEND_DIR / "updates"   # C:/dev/bg3-wow-friend/updates on Mason's PC
PORT = 8087
(ROOT / "server" / "logs").mkdir(parents=True, exist_ok=True)
LOG = open(ROOT / "server" / "logs" / "update-server.log", "a", buffering=1, encoding="utf-8")
sys.stdout = sys.stderr = LOG


BATON = hostenv.SHARED / "host" / "baton.json"


class Handler(http.server.SimpleHTTPRequestHandler):
    def list_directory(self, path):
        self.send_error(404)

    def do_GET(self):
        # who hosts the world now, for launchers with no synced BG3Shared of their own (a friend on ZeroTier but not on
        # the crew's Syncthing, 2026-12-02: Crewdoyle's launcher kept going to Mason after mightmoo took the baton)
        if self.path.split("?")[0] == "/baton.json":
            try:
                body = BATON.read_bytes()
            except OSError:
                return self.send_error(404)
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()


UPD.mkdir(parents=True, exist_ok=True)
http.server.ThreadingHTTPServer(("0.0.0.0", PORT), functools.partial(Handler, directory=str(UPD))).serve_forever()
