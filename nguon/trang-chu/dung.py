#!/usr/bin/env python3
"""Dựng trang chủ "công cụ theo việc cần làm" (index.html) từ nguon/trang-chu/cong-cu.json.
  python3 nguon/trang-chu/dung.py
"da_thu": chỉ đổi thành true khi đã thật sự chạy công cụ."""
import hashlib, html, json, os, pathlib
os.chdir(pathlib.Path(__file__).resolve().parents[2])
e = lambda s: html.escape(str(s), quote=True)
D = json.load(open('nguon/trang-chu/cong-cu.json', encoding='utf-8'))
NHOM = {n['ma']: n for n in D['nhom']}
CC = D['cong_cu']
for c in CC:
    assert c['nhom'] in NHOM and c['link'].startswith(('https://', 'http://')) and all(c.get(k) for k in ('ten', 'mo_ta', 'may')), 'thiếu mục: ' + c.get('ten', '?')
svg = lambda d, s=24: f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{d}</svg>'
def the(c):
    ten_nhom = NHOM[c['nhom']]['ten']
    thu = '<span class="badge">Đã thử</span>' if c['da_thu'] else ''
    return (f'<a class="chon" href="{e(c["link"])}" target="_blank" rel="noopener"><span class="ico {c["nhom"]}">{svg(NHOM[c["nhom"]]["hinh"])}</span>'
            f'<span class="chu"><strong>{e(c["ten"])}</strong>{thu}<span>{e(c["mo_ta"])}</span><small>{e(ten_nhom)} · {e(c["may"])}</small></span></a>\n')
cac_the = ''.join(map(the, CC))
chua = sum(not c['da_thu'] for c in CC)
ghi = 'Mình chọn theo lời giới thiệu của từng công cụ, chưa tự dùng thử.' if chua == len(CC) else f'Cái nào chưa ghi "Đã thử" là mình chưa tự dùng.'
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
<nav aria-label="Chính"><a class="nav" href="#chon">Gợi ý</a><a class="nav" href="#kho">Xem thêm</a><a class="nav" href="/vibe-code/">Kho công cụ</a>
<button id="den" type="button" class="btn theme chi-js"><span class="sang">Nền tối</span><span class="toi">Nền sáng</span></button></nav></div></header>
<section class="hero"><div class="wrap"><h1>Bạn muốn làm việc gì?</h1>
<p>Tìm công cụ, ứng dụng mà bạn cần làm.</p>
<form id="tim" class="tim chi-js" role="search"><label for="q" class="an">Tìm công cụ</label><input id="q" type="search" placeholder="Thử gõ: hóa đơn, chấm công, ghép video" autocomplete="off"><button type="submit">Tìm</button></form>
<p class="goi chi-js">Hoặc chọn nhanh: <button type="button" data-q="pdf">PDF</button><button type="button" data-q="video">Video</button><button type="button" data-q="chi tiêu">Chi tiêu</button><button type="button" data-q="quản lý tòa nhà">Tòa nhà</button><button type="button" data-q="học">Học tập</button></p>
<dl class="so chi-js"><div><dt>Công cụ để bạn chọn</dt><dd id="s1">{so_du_an}+</dd></div><div><dt>Lĩnh vực</dt><dd>{len(kho['cats'])}</dd></div><div><dt>Do người Việt làm</dt><dd id="s3">–</dd></div><div><dt>Cập nhật ngày</dt><dd id="s4">–</dd></div></dl></div></section>
<main class="wrap">
<section id="chon"><div class="dau-muc"><h2>Mấy việc hay gặp, xem thử nhé</h2><p class="mut">{ghi}</p></div><div class="luoi-chon">
{cac_the}</div><button type="button" id="xem-du" class="btn chi-js" style="margin-top:12px;width:100%">Xem cả {len(CC)} gợi ý</button></section>
<section id="kho" class="chi-js" aria-label="Khám phá kho dự án"><aside><h2>Bạn quan tâm mảng nào?</h2><div id="lv" role="group" aria-label="Lĩnh vực"></div></aside>
<div class="kq"><div class="dau-muc"><h2 id="ten-muc">Xem thêm nhiều nữa</h2><span id="so" class="mut" role="status">Đang tải…</span></div>
<div class="loc"><label>Xếp theo <select id="xep"><option value="q">Điểm cao</option><option value="s">Nhiều người thích</option><option value="p">Mới cập nhật</option></select></label><label class="o"><input type="checkbox" id="thu"> Mở dùng thử được</label><button type="button" id="bo-loc" class="btn" hidden>Xóa bộ lọc</button></div>
<div id="ds" class="grid"></div><p id="trong" class="card" hidden></p><button type="button" id="them" class="btn" hidden>Xem thêm</button>
<p class="mut nho">Thông tin và điểm được lấy tự động từ GitHub, mình chưa dùng thử hết. Trước khi cài, bạn nhớ xem kỹ cho yên tâm nhé. <a href="/vibe-code/">Xem cách chấm điểm và cả kho</a>.</p></div></section>
</main>
<section class="cu"><div class="wrap"><div><h2>Cú Học Giỏi</h2><p>Ứng dụng mình làm để các con lớp 1 đến lớp 5 ôn Toán, Tiếng Việt và Tiếng Anh.</p></div>
<p style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><a class="nut" href="/bevuihoc/">Vào học trên web</a><a class="open" href="/ung-dung/cu-hoc-gioi/">Xem và tải về</a></p></div></section>
<footer class="wrap"><span class="mut">Đặng Ngọc Sơn</span><a class="nav" href="mailto:sondn3105@gmail.com">sondn3105@gmail.com</a><a class="nav" href="https://github.com/dangngocson31">github.com/dangngocson31</a></footer>
<script src="/trang-chu/trang.js?v={v}"></script>
</body>
</html>
''', encoding='utf-8')
print(f'Trang chủ: {len(CC)} công cụ chọn sẵn, khoảng {so_du_an} dự án trong kho, {chua} chưa thử')
