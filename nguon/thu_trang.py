"""Mở mọi trang ở khổ điện thoại và máy tính, nền sáng và tối: không lỗi JavaScript, không tràn ngang, không thiếu ảnh."""
import atexit, functools, http.server, pathlib, shutil, subprocess, sys, tempfile, threading
from playwright.sync_api import sync_playwright
G = pathlib.Path(__file__).resolve().parent.parent
# vivuzo/ ở kho này chỉ là trang chuyển hướng: dựng trang thật của vivuzo.com ra thư mục tạm để mở thử cùng
V = pathlib.Path(tempfile.mkdtemp(prefix="thu-vivuzo-", dir=G)); atexit.register(shutil.rmtree, V, True)
subprocess.run([sys.executable, str(G / "nguon/vivuzo/xuat.py"), str(V)], check=True)
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory=str(G))); threading.Thread(target=s.serve_forever, daemon=True).start()
U = f"http://127.0.0.1:{s.server_port}/"; loi = []; TR = ["ung-dung/"] + sorted(f"ung-dung/{x.parent.name}/" for x in G.glob("ung-dung/*/index.html")) + ["vibe-code/", "bevuihoc/"] + sorted(x.parent.relative_to(G).as_posix() + "/" for x in G.glob("vivuzo/**/index.html")) + sorted(x.parent.relative_to(G).as_posix() + "/" for x in V.glob("**/index.html"))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    for w in (360, 1280):
        for nen in ("light", "dark"):
            c = b.new_context(viewport={"width": w, "height": 800}, color_scheme=nen); c.route(lambda u: not u.startswith(U), lambda r: r.abort())
            for t in TR:
                g = c.new_page(); k = f"{t} {w}px {nen}"; g.on("pageerror", lambda e: loi.append(f"{k}: {e}")); g.on("response", lambda r: r.status >= 400 and loi.append(f"{k}: thiếu {r.url}"))
                g.goto(U + t); g.wait_for_timeout(400); x = g.evaluate("document.documentElement.scrollWidth-innerWidth"); x > 0 and loi.append(f"{k}: tràn ngang {x}px"); g.close()
print(f"{len(TR)} trang, {len(loi)} lỗi"); print("\n".join(loi)); sys.exit(bool(loi))
