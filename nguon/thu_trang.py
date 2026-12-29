"""Mở mọi trang ở khổ điện thoại và máy tính, nền sáng và tối: không lỗi JavaScript, không tràn ngang, không thiếu ảnh."""
import functools, http.server, pathlib, sys, threading
from playwright.sync_api import sync_playwright
G = pathlib.Path(__file__).resolve().parent.parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(G))); threading.Thread(target=s.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{s.server_port}/"; loi = []; TR = ["", "#nhom=media", "tu-sach/", "tu-sach/doc/?s=as-a-man-thinketh", "tu-sach/doc/?s=franklin-autobiography&c=11", "ung-dung/"] + sorted(f"ung-dung/{x.parent.name}/" for x in G.glob("ung-dung/*/index.html")) + ["vibe-code/", "bevuihoc/"]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for w in (360, 1280):
        for nen in ("light", "dark"):
            c = b.new_context(viewport={"width": w, "height": 800}, color_scheme=nen); c.route(lambda u: not u.startswith(U), lambda r: r.abort())
            for t in TR:
                g = c.new_page(); k = f"{t} {w}px {nen}"; g.on("pageerror", lambda e: loi.append(f"{k}: {e}")); g.on("response", lambda r: r.status >= 400 and loi.append(f"{k}: thiếu {r.url}"))
                g.goto(U + t); g.wait_for_timeout(400); x = g.evaluate("document.documentElement.scrollWidth-innerWidth"); x > 0 and loi.append(f"{k}: tràn ngang {x}px"); g.close()
print(f"{len(TR)} trang, {len(loi)} lỗi"); print("\n".join(loi)); sys.exit(bool(loi))
