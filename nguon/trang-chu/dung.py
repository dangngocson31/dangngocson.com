#!/usr/bin/env python3
"""Dựng trang chủ (index.html): ô tìm và danh mục lấy từ vibe-code/du-lieu.json.
  python3 nguon/trang-chu/dung.py"""
import hashlib, html, json, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parents[2])
e = lambda s: html.escape(str(s), quote=True)
kho = json.load(open('vibe-code/du-lieu.json', encoding='utf-8'))
def dem():
    m = {}
    for r in [r for c in kho['cats'] for r in c['repos']] + kho['vn']['repos']:
        if r.get('dv'): m[r['id']] = 1
    return len(m)
so_du_an = dem() // 50 * 50
v = hashlib.sha256(b''.join(open(f, 'rb').read() for f in ('trang-chu/trang.css', 'trang-chu/trang.js'))).hexdigest()[:8]
TIEU_DE = 'Đặng Ngọc Sơn: tìm công cụ, ứng dụng bạn cần'
MO_TA = 'Tìm công cụ, ứng dụng mà bạn cần làm, có mô tả tiếng Việt dễ đọc.'
pathlib.Path('index.html').write_text(f'''<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="utf-8">
<title>{TIEU_DE}</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{MO_TA}">
<link rel="canonical" href="https://dangngocson.com/">
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{TIEU_DE}"><meta property="og:description" content="{MO_TA}">
<meta property="og:url" content="https://dangngocson.com/">
<meta property="og:image" content="https://dangngocson.com/trang-chu/chia-se.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Đặng Ngọc Sơn"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/tu-sach/bieu-tuong.svg">
<link rel="stylesheet" href="/trang-chu/trang.css?v={v}">
<script>(function(){{var r=document.documentElement,v;try{{v=localStorage.getItem('pho-nen')}}catch(e){{}}
if(!v)v=window.matchMedia&&matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';r.setAttribute('data-theme',v);r.className='js'}})()</script>
</head>
<body>
<header><div class="wrap"><a class="hieu" href="/"><img src="/tu-sach/anh/son.webp" width="40" height="40" alt="">Đặng Ngọc Sơn</a>
<nav aria-label="Chính"><a class="nav" href="/vibe-code/">Kho công cụ</a><a class="nav" href="/bevuihoc/">Cú Học Giỏi</a>
<button id="den" type="button" class="btn theme chi-js"><span class="sang">Nền tối</span><span class="toi">Nền sáng</span></button></nav></div></header>
<div class="mo"><div class="wrap"><h1>Bạn muốn làm việc gì?</h1><p>Tìm công cụ, ứng dụng mà bạn cần làm.</p></div></div>
<div class="thanh chi-js"><form id="tim" class="wrap o-tim" role="search"><label for="q" class="an">Tìm công cụ</label>
<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>
<input id="q" type="search" placeholder="Thử gõ: hóa đơn, chấm công, ghép video" autocomplete="off" enterkeyhint="search"><button type="button" id="xoa-chu" aria-label="Xóa chữ đang tìm" hidden>✕</button><kbd aria-hidden="true">/</kbd></form></div>
<div class="duoi chi-js"><p class="wrap goi">Hay tìm: <button type="button" data-q="pdf">PDF</button><button type="button" data-q="video">Video</button><button type="button" data-q="hóa đơn">Hóa đơn</button><button type="button" data-q="quản lý">Quản lý</button><button type="button" data-q="học">Học tập</button></p></div>
<main class="wrap">
<div id="lv" class="chi-js" role="group" aria-label="Lĩnh vực"></div>
<button type="button" id="mo-lv" class="btn chi-js" aria-expanded="false">Xem thêm lĩnh vực</button>
<section id="kho" class="chi-js" aria-label="Kết quả">
<div class="cong-cu"><h2 id="ten-muc">Nổi bật trong kho</h2><span id="so" class="mut" role="status">Đang tải…</span>
<div class="loc"><label><span class="an">Xếp theo</span><select id="xep"><option value="q">Điểm cao</option><option value="s">Nhiều người thích</option><option value="p">Mới cập nhật</option></select></label><label class="o"><input type="checkbox" id="thu"> Mở dùng thử được</label><button type="button" id="bo-loc" class="btn" hidden>Xóa bộ lọc</button></div></div>
<div id="ds" class="grid"></div><p id="trong" class="card" hidden></p><button type="button" id="them" class="btn" hidden>Xem thêm</button>
<p class="mut nho">Thông tin được lấy tự động từ GitHub, cập nhật ngày <span id="s4">…</span>. Mình chưa dùng thử hết, trước khi cài bạn nhớ xem kỹ cho yên tâm nhé.</p></section>
<noscript><p class="card">Bạn bật JavaScript để tìm công cụ, hoặc xem <a href="/vibe-code/">kho công cụ</a>.</p></noscript>
</main>
<section class="cu"><div class="wrap"><div><h2>Cú Học Giỏi</h2><p>Ứng dụng mình làm để các con lớp 1 đến lớp 5 ôn Toán, Tiếng Việt và Tiếng Anh.</p></div>
<p style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><a class="nut" href="/bevuihoc/">Vào học trên web</a><a class="open" href="/ung-dung/cu-hoc-gioi/">Xem và tải về</a></p></div></section>
<footer class="wrap"><span class="mut">Đặng Ngọc Sơn</span><a class="nav" href="mailto:sondn3105@gmail.com">sondn3105@gmail.com</a><a class="nav" href="https://github.com/dangngocson31">github.com/dangngocson31</a></footer>
<script src="/trang-chu/trang.js?v={v}"></script>
</body>
</html>
''', encoding='utf-8')
print(f'Trang chủ: khoảng {so_du_an} công cụ trong kho')
