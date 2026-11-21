"""Run a GM command on a BG3 worldserver over SOAP (the GM account DND).

  python tools/gm.py ".dnd spawncheck"
  python tools/gm.py ".dnd spawncheck fix"
  python tools/gm.py --test ".dnd party"      the test realm (tools/test_realm.py)

Only ever talks to this project's servers (127.0.0.1:7979 the play realm, :7980 the test realm); the live wotlk server
is not touched.
"""
import base64
import sys
import urllib.request
from xml.sax.saxutils import escape

PORTS = {"live": 7979, "test": 7980}
USER, PASSWORD = "DND", "dnd"


def run(command, realm="live"):
    body = f"""<?xml version="1.0" encoding="utf-8"?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/" xmlns:ns1="urn:AC">
<SOAP-ENV:Body><ns1:executeCommand><command>{escape(command.lstrip('.'))}</command></ns1:executeCommand></SOAP-ENV:Body>
</SOAP-ENV:Envelope>"""
    req = urllib.request.Request(f"http://127.0.0.1:{PORTS[realm]}/", data=body.encode(), method="POST")
    req.add_header("Content-Type", "text/xml")
    req.add_header("Authorization", "Basic " + base64.b64encode(f"{USER}:{PASSWORD}".encode()).decode())
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            text = r.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        text = e.read().decode("utf-8", "replace")
    import re
    m = re.search(r"<result>(.*?)</result>", text, re.S) or re.search(r"<faultstring>(.*?)</faultstring>", text, re.S)
    out = m.group(1) if m else text
    return out.replace("&#xD;", "").replace("&#xA;", "\n").replace("&lt;", "<").replace("&gt;", ">").replace("&amp;", "&")


if __name__ == "__main__":
    args = sys.argv[1:]
    realm = "test" if args[:1] == ["--test"] else "live"
    print(run(" ".join(args[1:] if realm == "test" else args), realm))
