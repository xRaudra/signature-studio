"""Run Signature Studio locally with optional uploads via the signed-in GitHub CLI."""
import base64
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import re
import subprocess
import webbrowser

REPO = "xRaudra/portfolio-website"
FOLDER = "media/signature-assets"

def publish(name, content):
    if not re.fullmatch(r"(?:icon-[0-9]{13}\.png|portrait-[0-9]{13}\.gif)", name):
        raise ValueError("Unexpected image name")
    raw = base64.b64decode(content, validate=True)
    if name.endswith(".png"):
        if not raw.startswith(b"\x89PNG\r\n\x1a\n") or raw[16:24] != bytes.fromhex("0000009000000090"):
            raise ValueError("Expected a generated square PNG")
    elif not raw.startswith((b"GIF87a", b"GIF89a")) or raw[6:10] not in (bytes.fromhex("8601a401"),bytes.fromhex("82008c00")):
        raise ValueError("Expected a generated portrait GIF")
    # Omitting sha ensures GitHub will never replace an existing file.
    subprocess.run(["gh", "api", "--silent", "--method", "PUT", f"repos/{REPO}/contents/{FOLDER}/{name}", "--input", "-"],
        input=json.dumps(dict(message="Add signature asset "+name,branch="main",content=content)).encode(),check=True,timeout=60)

class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body, mime="text/plain"):
        self.send_response(code)
        self.send_header("Content-Type", mime+"; charset=utf-8")
        self.send_header("Content-Security-Policy", "frame-ancestors 'none'; base-uri 'none'; object-src 'none'; connect-src 'self'")
        self.send_header("Cache-Control","no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path!="/" or self.headers.get("Host")!=self.server.address:
            return self.send_error(404)
        html=Path(__file__).with_name("index.html").read_bytes()
        self.reply(200,html.replace(b"const localUploads=false", b"const localUploads=true"),"text/html")

    def do_POST(self):
        if (self.headers.get("Host")!=self.server.address or self.headers.get("Origin")!="http://"+self.server.address
            or self.path!="/upload" or self.headers.get("Content-Type")!="application/json"
            or self.headers.get("X-Studio")!="image"):
            return self.send_error(403)
        try:
            size=int(self.headers.get("Content-Length",0))
            if not 0<size<5000000:
                raise ValueError()
            item=json.loads(self.rfile.read(size))
            publish(item["name"],item["content"])
        except (ValueError,TypeError,KeyError):
            return self.reply(400,b"Image validation failed.")
        except (OSError,subprocess.SubprocessError):
            return self.reply(502,b"Check the terminal for GitHub errors.")
        self.reply(201,b"Uploaded")

if __name__=="__main__":
    try:
        subprocess.run(["gh","auth","status"],check=True)
        permission=subprocess.check_output(["gh","api","repos/"+REPO,"--jq",".permissions.push"],text=True)
        if permission.strip()!="true":
            raise SystemExit("GitHub account needs write access to "+REPO)
    except (OSError,subprocess.SubprocessError):
        raise SystemExit("Install GitHub CLI and run gh auth login with portfolio access.")
    with HTTPServer(("127.0.0.1",0),Handler) as server:
        server.address="127.0.0.1:"+str(server.server_port)
        print("Open http://"+server.address+" and enable automatic uploads. Press Ctrl+C to exit.")
        webbrowser.open("http://"+server.address)
        try: server.serve_forever()
        except KeyboardInterrupt: pass
