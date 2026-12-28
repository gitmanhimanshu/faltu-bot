"""Faltu Bot chalane ke liye:  python app.py   phir http://localhost:8000 kholo."""
import gzip
import json
import os
import threading
from collections import OrderedDict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote

import awaaz
from engine import Session
from yaad import Yaad, open_db

PORT = int(os.environ.get("PORT", 8000))
PAGES = {"/": Path(__file__).with_name("landing.html"), "/chat": Path(__file__).with_name("index.html"),
         "/game": Path(__file__).with_name("game.html"), "/teer": Path(__file__).with_name("teer.html")}
REPORTS = {"/report": Path(__file__).with_name("test_report.html"),  # hazaar_test.py banata hai
           "/lakh": Path(__file__).with_name("lakh_report.html"),    # lakh_test.py banata hai
           "/users": Path(__file__).with_name("user_report.html")}   # user_test.py banata hai
# Google verification, sitemap, llms.txt, icon: web/ ki har file seedha / par milti hai
KIND = {".html": "text/html", ".txt": "text/plain", ".xml": "application/xml", ".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".js": "text/javascript", ".css": "text/css",
        ".ico": "image/x-icon", ".webmanifest": "application/manifest+json"}
WEB = {"/" + f.name: f for f in Path(__file__).with_name("web").glob("*") if f.suffix in KIND}
WEB["/funny-replies"] = WEB.pop("/funny-replies.html")  # python replies_page.py se banta hai
WEB.update({"/funny-replies/" + f.stem: f for f in Path(__file__).with_name("web").glob("funny-replies/*.html")})
WEB["/blog"] = WEB.pop("/blog.html")  # lekh blog_page.py mein hain
WEB.update({"/blog/" + (f.stem if f.suffix == ".html" else f.name): f for f in Path(__file__).with_name("web").glob("blog/*") if f.suffix in KIND})
KIND[".mp3"] = "audio/mpeg"
WEB.update({"/sounds/" + f.name: f for f in awaaz.FILES.values()})
NAHI_MILA = """<!DOCTYPE html><html lang="hi-Latn"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>404: yeh page bhaag gaya | Faltu Bot</title><style>body{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:14px;padding:24px;box-sizing:border-box;text-align:center;background:#0f4c43;color:#fff;font:500 19px/1.5 system-ui,sans-serif}h1{margin:0;font-size:34px;line-height:1.15}p{margin:0;max-width:42ch}a{color:#ffc83d;padding:10px}</style>
<img src="/logo.svg" alt="" width="88" height="88"><h1>404: yeh page bhaag gaya</h1><p>Udhaar maang liya hoga kisi ne. Ab wapas nahi aayega, humne try kar liya.</p><p><a href="/chat">Bot se chat karo</a> <a href="/funny-replies">Funny replies</a> <a href="/">Ghar chalo</a></p></html>""".encode()
MAX_SESSIONS = 1000


def naya_pata(html):
    """kalakar.js aur khel.css din bhar cache mein rehte hain; badalte hi naya ?v= lag jaata hai, purana kabhi nahi chalta."""
    for naam in ("/kalakar.js", "/khel.css"):
        html = html.replace(f'"{naam}"'.encode(), f'"{naam}?v={WEB[naam].stat().st_mtime_ns // 10**6}"'.encode())
    return html


YAAD_FILE = os.environ.get("YAAD", Path(__file__).with_name("yaad.db"))

sessions = OrderedDict()
yaadein = OrderedDict()  # user -> bol chuki lines
db = open_db(YAAD_FILE)
lock = threading.Lock()


def recent(store, key, make):
    if key not in store:
        store[key] = make()
    store.move_to_end(key)
    if len(store) > MAX_SESSIONS:
        store.popitem(last=False)
    return store[key]


def answer(session_id, user, message, baje=()):
    with lock:
        yaad = recent(yaadein, user, lambda: Yaad(user, db))
        session = recent(sessions, (user, session_id), lambda: Session(yaad))
        session.yaad = yaad
        reply = session.reply(message)
        awaaz.button_se_baje(session, baje)
        maanga = session.raasta != "madad" and awaaz.maanga_kya(message)
        sound = awaaz.awaaz(session, message, reply, maanga)
        if maanga and sound:
            reply = session.fresh(awaaz.LINES) or reply
        return {"reply": reply, "sound": sound, "gambhir": awaaz.gambhir(session, message)}


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, kind="application/json"):
        if not isinstance(body, bytes):
            body = json.dumps(body, ensure_ascii=False).encode()
        self.send_response(status)
        self.send_header("Content-Type", kind if kind.startswith(("image/", "audio/")) else kind + "; charset=utf-8")
        if len(body) > 900 and not kind.startswith(("image/", "audio/")) and "gzip" in self.headers.get("Accept-Encoding", ""):
            body = gzip.compress(body, 6)
            self.send_header("Content-Encoding", "gzip")
        self.send_header("Vary", "Accept-Encoding")
        if self.command != "POST" and status == 200:
            self.send_header("Cache-Control", "public, max-age=86400" if kind.startswith("image/") or kind in ("text/javascript", "text/css") else "public, max-age=300" if kind.startswith("audio/") else "no-cache")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        path = unquote(self.path.split("?")[0])
        page = PAGES.get(path)
        if page:
            self.send(200, naya_pata(page.read_bytes()), "text/html")
        elif path == "/sounds.json":
            self.send(200, awaaz.button_suchi())
        elif path in WEB:
            self.send(200, WEB[path].read_bytes(), KIND[WEB[path].suffix])
        elif self.path in REPORTS and REPORTS[self.path].exists():
            self.send(200, REPORTS[self.path].read_bytes(), "text/html")
        elif len(path) > 1 and path.endswith("/") and (path[:-1] in PAGES or path[:-1] in WEB):
            self.send_response(301)
            self.send_header("Location", path[:-1])
            self.send_header("Content-Length", "0")
            self.end_headers()
        else:
            self.send(404, NAHI_MILA, "text/html")

    do_HEAD = do_GET  # link preview wale bots pehle yahi poochhte hain

    def do_POST(self):
        if self.path != "/chat":
            return self.send(404, {"error": "not found"})
        try:
            size = int(self.headers.get("Content-Length", 0))
            if not 0 < size <= 10_000:
                raise ValueError
            data = json.loads(self.rfile.read(size))
            message, session_id = data["message"], data["session"]
            user = data.get("user", session_id)
            baje = data.get("baje", [])
            if not (isinstance(baje, list) and all(isinstance(b, str) for b in baje)):
                raise ValueError
            if not (isinstance(message, str) and message.strip() and isinstance(session_id, str) and isinstance(user, str)):
                raise ValueError
        except (ValueError, KeyError, TypeError):
            return self.send(400, {"error": "bad request"})
        self.send(200, answer(session_id[:64], user[:64], message, baje[-50:]))

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    ThreadingHTTPServer.request_queue_size = 64  # ek page kai file ek saath maangta hai
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print(f"Faltu Bot taiyaar hai: http://localhost:{PORT}  (band karne ke liye Ctrl+C)", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Tata!")
