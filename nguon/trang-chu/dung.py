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
hinh = lambda ma: f'<span class="ico {ma}"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{NHOM[ma]["hinh"]}</svg></span>'
nhom = ''.join(f'<button type="button" class="tile" data-nhom="{m}" data-ten="{e(n["ten"])}" aria-pressed="false">{hinh(m)}<span style="display:flex;flex-direction:column;text-align:left"><strong style="font-weight:600">{e(n["ten"])}</strong><span class="mut" style="font-size:14px">{sum(c["nhom"] == m for c in CC)} công cụ</span></span></button>' for m, n in NHOM.items())
def the(c):
    ten_nhom = NHOM[c['nhom']]['ten']
    tim = ' '.join([c['ten'], c['mo_ta'], c['may'], ten_nhom])
    thu = '<span class="badge">Đã thử</span>' if c['da_thu'] else '<span class="badge">Chưa thử</span>'
    return (f'<article class="card" data-nhom="{c["nhom"]}" data-tim="{e(tim)}"><div class="dau">{hinh(c["nhom"])}<div><h3>{e(c["ten"])}</h3><p class="mut nho">{e(ten_nhom)}</p></div></div>'
            f'<p class="mo">{e(c["mo_ta"])}</p><p class="mut nho">Chạy trên: {e(c["may"])}</p>'
            f'<div class="chan">{thu}<a class="open" href="{e(c["link"])}" target="_blank" rel="noopener" aria-label="Mở công cụ {e(c["ten"])}">Mở công cụ</a></div></article>\n')
cac_the = ''.join(map(the, CC))
chua = sum(not c['da_thu'] for c in CC)
ghi = ('Hiện chưa công cụ nào tôi tự chạy thử.' if chua == len(CC) else f'Còn {chua} công cụ tôi chưa tự chạy thử.')
v = hashlib.sha256(b''.join(open(f, 'rb').read() for f in ('trang-chu/trang.css', 'trang-chu/trang.js'))).hexdigest()[:8]
TIEU_DE = 'Đặng Ngọc Sơn: công cụ theo việc cần làm'
MO_TA = 'Công cụ có dấu hiệu làm bằng AI, xếp theo việc cần làm: hóa đơn, PDF, ảnh, video, học tập, thói quen.'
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
<nav aria-label="Chính"><a class="nav" href="#cong-cu">Công cụ</a><a class="nav" href="/vibe-code/">Kho quét</a>
<button id="den" type="button" class="btn theme chi-js"><span class="sang">Nền tối</span><span class="toi">Nền sáng</span></button></nav></div></header>
<section class="wrap hero"><h1>Bạn muốn làm việc gì?</h1>
<p class="mut" style="margin:0;max-width:600px;font-size:18px">Công cụ có dấu hiệu làm bằng AI, chọn theo việc cần làm.</p>
<label class="tim chi-js">Tìm công cụ<input id="q" type="search" placeholder="Ví dụ: hóa đơn, video, PDF" autocomplete="off"></label></section>
<section class="wrap chi-js" aria-label="Nhóm việc"><div class="cats">{nhom}</div></section>
<main id="cong-cu" class="wrap">
<div class="dau-muc"><h2 id="ten-muc">{len(CC)} công cụ chọn lọc</h2><div class="chi-js" style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><span id="so" class="mut" role="status">Đang hiện {len(CC)} công cụ</span><button type="button" id="bo-loc" class="btn" hidden>Xem tất cả</button></div></div>
<div class="grid">
{cac_the}</div>
<p id="trong" class="card" style="margin:0" hidden>Chưa có công cụ phù hợp. Bạn thử từ “hóa đơn”, “video”, “PDF”, hoặc tìm trong <a href="/vibe-code/">kho quét tự động</a>.</p>
<div class="card ghi"><h2>Cách đọc thẻ công cụ</h2><p>Mô tả lấy theo giới thiệu của từng dự án. {ghi}</p></div>
</main>
<section class="cu"><div class="wrap"><div><h2>Cú Học Giỏi</h2><p>Ứng dụng tôi làm, ôn Toán, Tiếng Việt, Tiếng Anh cho học sinh lớp 1 đến lớp 5.</p></div>
<p style="display:flex;flex-wrap:wrap;gap:12px;align-items:center"><a class="nut" href="/bevuihoc/">Học trên web</a><a class="open" href="/ung-dung/cu-hoc-gioi/">Xem và tải ứng dụng</a></p></div></section>
<footer class="wrap"><span class="mut">Đặng Ngọc Sơn</span><a class="nav" href="mailto:sondn3105@gmail.com">sondn3105@gmail.com</a><a class="nav" href="https://github.com/dangngocson31">github.com/dangngocson31</a></footer>
<script src="/trang-chu/trang.js?v={v}"></script>
</body>
</html>
''', encoding='utf-8')
print(f'Trang chủ: {len(CC)} công cụ, {len(NHOM)} nhóm, {chua} chưa thử')
