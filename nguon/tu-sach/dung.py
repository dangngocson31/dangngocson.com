#!/usr/bin/env python3
"""Dựng trang chủ Tủ sách (index.html) từ nguon/tu-sach/sach.json.
  python3 nguon/tu-sach/dung.py
Thêm sách: thêm một mục vào sach.json rồi chạy lại."""
import hashlib, html, json, os
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
e = lambda s: html.escape(str(s), quote=True)
D = json.load(open('nguon/tu-sach/sach.json', encoding='utf-8'))
TEN_CD = {c['ma']: c['ten'] for c in D['chu_de']}
ids = [s['id'] for s in D['sach']]
assert len(ids) == len(set(ids)), 'trùng id sách'
for s in D['sach']:
    assert s['cd'] in TEN_CD and all(s.get(k) for k in ('id', 'ten', 'tg', 'y', 'thu')), 'thiếu mục: ' + s.get('id', '?')

CU = '<svg class="cu" aria-hidden="true" viewBox="0 0 116 140"><path d="M22 34 34 8l18 16h12L82 8l12 26v62a36 36 0 0 1-72 0z" fill="#8a5a34"/><ellipse cx="58" cy="98" rx="24" ry="30" fill="#f0c987"/><circle cx="42" cy="48" r="17" fill="#fff"/><circle cx="74" cy="48" r="17" fill="#fff"/><circle cx="44" cy="49" r="8" fill="#17302a"/><circle cx="72" cy="49" r="8" fill="#17302a"/><path d="m52 62 6 11 6-11z" fill="#e0a526"/><path d="M40 130v10m10-10v10m16-10v10m10-10v10" stroke="#e0a526" stroke-width="5"/></svg>'

ke = ''
for c in D['chu_de']:
    gay = ''.join(f'<button type="button" class="gay c{n % 3}" data-id="{s["id"]}" aria-pressed="false" aria-controls="dang-mo" aria-label="{e(s["ten"])}, {e(s["tg"])}"><span>{e(s.get("gay", s["ten"]))}</span></button>'
                  for n, s in enumerate(x for x in D['sach'] if x['cd'] == c['ma']))
    ke += f'<div class="ngan {c["ma"]}"><div class="day">{gay}</div><p>{e(c["ten"])}</p></div>'
ke += CU

the = ''.join(f'<article class="the {s["cd"]}" id="{s["id"]}" data-cd="{s["cd"]}"><p class="cd">{e(TEN_CD[s["cd"]])}</p><h3>{e(s["ten"])}</h3><p class="tg">{e(s["tg"])}</p><p class="y">{e(s["y"])}</p><p class="thu"><strong>Thử:</strong> {e(s["thu"])}</p></article>\n' for s in D['sach'])
loc = '<button type="button" data-loc="" aria-pressed="true">Tất cả</button>' + ''.join(f'<button type="button" data-loc="{c["ma"]}" aria-pressed="false">{e(c["ten"])}</button>' for c in D['chu_de'])
dau = D['sach'][0]
MO_TA = 'Sách gợi ý về tâm lý, kỹ năng sống, kinh tế và quản trị. Mỗi cuốn một điều mang về dùng.'
v = hashlib.sha256(open('tu-sach/trang.css', 'rb').read() + open('tu-sach/trang.js', 'rb').read()).hexdigest()[:8]

open('index.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="utf-8">
<title>Đặng Ngọc Sơn: tủ sách</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{MO_TA}">
<meta name="theme-color" content="#e4ece7">
<link rel="canonical" href="https://dangngocson.com/">
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">
<meta property="og:title" content="Đặng Ngọc Sơn: tủ sách"><meta property="og:description" content="{MO_TA}">
<meta property="og:url" content="https://dangngocson.com/">
<meta property="og:image" content="https://dangngocson.com/tu-sach/anh/chia-se.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Đặng Ngọc Sơn"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/tu-sach/bieu-tuong.svg">
<link rel="stylesheet" href="/tu-sach/trang.css?v={v}">
<script>(function(){{var r=document.documentElement,v;try{{v=localStorage.getItem('pho-nen')}}catch(e){{}}
if(!v)v=window.matchMedia&&matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';r.setAttribute('data-theme',v);r.className='js'}})()</script>
</head>
<body>
<a class="bo-qua" href="#noi-dung">Tới nội dung</a>
<header class="bo dau"><a class="hieu" href="/">Đặng Ngọc Sơn</a>
<nav aria-label="Chính"><a href="#tu-sach">Tủ sách</a><a href="/bevuihoc/">Cú Học Giỏi</a><a href="/vibe-code/">Vibe code</a>
<button id="den" type="button"><span class="sang">Bản tối</span><span class="toi">Bản sáng</span></button></nav></header>
<main id="noi-dung" class="bo">
<section class="mo-dau"><img class="chan-dung" src="/tu-sach/anh/son.webp" width="480" height="480" alt="Đặng Ngọc Sơn"><div><h1>Mỗi cuốn sách, một điều mang về dùng.</h1>
<p>Sách gợi ý về tâm lý, kỹ năng sống, kinh tế và quản trị.<span class="chi-js"> Rút một cuốn xuống xem thử.</span></p></div></section>
<section class="chi-js" aria-label="Kệ sách">
<div class="ke">{ke}</div>
<div class="dang-mo" id="dang-mo" aria-live="polite"><div><p class="cd">{e(TEN_CD[dau["cd"]])}</p><h2>{e(dau["ten"])}</h2><p class="tg">{e(dau["tg"])}</p></div>
<div><p class="y">{e(dau["y"])}</p><p class="thu"><strong>Thử:</strong> <span>{e(dau["thu"])}</span></p></div></div>
</section>
<section id="tu-sach" class="tu"><h2>Cả tủ sách</h2>
<div class="chi-js cong-cu"><label class="an" for="q">Tìm sách</label><input id="q" type="search" placeholder="Tìm theo tên sách, tác giả, ý chính" autocomplete="off">
<div class="loc" role="group" aria-label="Chủ đề">{loc}</div></div>
<div class="luoi">
{the}</div>
<p id="trong" hidden>Chưa có cuốn nào khớp. Bạn thử từ khác nhé.</p>
<p class="nho">Phần tóm ý là cách diễn đạt của trang này, không trích từ sách.</p></section>
<section class="lam" aria-label="Dự án">
<div class="cu-hoc"><h2>Cú Học Giỏi</h2><p>Ứng dụng ôn Toán, Tiếng Việt, Tiếng Anh cho học sinh lớp 1 đến lớp 5.</p>
<p class="nut"><a href="/bevuihoc/">Học trên web</a><a href="/ung-dung/cu-hoc-gioi/">Xem và tải ứng dụng</a></p></div>
<a class="vibe" href="/vibe-code/"><h2>Vibe code</h2><p>Tổng hợp dự án làm bằng AI trên GitHub, cập nhật hằng ngày.</p><strong>Xem danh sách</strong></a>
</section>
</main>
<footer class="bo chan"><span>Đặng Ngọc Sơn</span><a href="mailto:sondn3105@gmail.com">sondn3105@gmail.com</a><a href="https://github.com/dangngocson31">github.com/dangngocson31</a></footer>
<script src="/tu-sach/trang.js?v={v}"></script>
</body>
</html>
''')
print(f'Tủ sách: {len(D["sach"])} cuốn')
