"""Run a GM command on the BG3 worldserver over SOAP (localhost:7979, the GM account DND).

  python tools/gm.py ".dnd spawncheck"
  python tools/gm.py ".dnd spawncheck fix"

Only ever talks to this project's server (127.0.0.1:7979); the live wotlk server is not touched.
"""
import base64
import sys
import urllib.request
from xml.sax.saxutils import escape

URL = "http://127.0.0.1:7979/"
USER, PASSWORD = "DND", "dnd"


def run(command):
    body = f"""<?xml version="1.0" encoding="utf-8"?>
<SOAP-ENV:Envelope xmlns:SOAP-ENV="http://schemas.xmlsoap.org/soap/envelope/" xmlns:ns1="urn:AC">
<SOAP-ENV:Body><ns1:executeCommand><command>{escape(command.lstrip('.'))}</command></ns1:executeCommand></SOAP-ENV:Body>
</SOAP-ENV:Envelope>"""
    req = urllib.request.Request(URL, data=body.encode(), method="POST")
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
    print(run(" ".join(sys.argv[1:])))
