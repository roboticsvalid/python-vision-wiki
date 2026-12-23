import json
import threading
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

STATE = {"count": {"bolt": 0, "nut": 0, "washer": 0}, "last": "-", "photo": b""}

PAGE = """<meta name=viewport content="width=device-width"><meta charset=utf-8>
<body style="font-family:sans-serif;background:#0f2747;color:#fff;padding:16px">
<h2>벨트 1 현황</h2><h1 id=c>-</h1><p id=l></p><img id=p style="width:100%">
<script>setInterval(async()=>{let s=await(await fetch('/state')).json();
c.textContent=Object.entries(s.count).map(e=>e[0]+' '+e[1]).join('   ');l.textContent='마지막: '+s.last;
p.src='/photo?'+Date.now()},1000)</script>"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/state":                             # 숫자만 달라고 하면 JSON을 준다
            kind, body = "application/json", json.dumps({k: v for k, v in STATE.items() if k != "photo"}).encode()
        elif self.path.startswith("/photo"):                  # 마지막 화면
            kind, body = "image/jpeg", STATE["photo"]
        else:                                                 # 그 밖에는 화면을 준다
            kind, body = "text/html", PAGE.encode()
        self.send_response(200)
        self.send_header("Content-Type", kind)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):                             # 접속 기록을 화면에 찍지 않는다
        pass

def start(port=8000):
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()

if __name__ == "__main__":
    start()
    STATE["count"]["bolt"] = 3
    print(urllib.request.urlopen("http://127.0.0.1:8000/state").read().decode())   # 휴대폰 대신 직접 물어본다
# {"count": {"bolt": 3, "nut": 0, "washer": 0}, "last": "-"}
