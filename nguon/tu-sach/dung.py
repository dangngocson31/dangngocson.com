#!/usr/bin/env python3
"""Dựng trang Tủ sách (tu-sach/index.html) từ nguon/tu-sach/sach.json.
  python3 nguon/tu-sach/dung.py
Thêm sách: thêm một mục vào sach.json, chạy nhap-sach.py rồi chạy lại tệp này.
Bản dịch: tu-sach/sach/<id>/vi-<số chương>.html (chỉ gồm p, h2, h3, ol, li, strong, em, blockquote)."""
import collections, hashlib, html, json, os, pathlib
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
e = lambda s: html.escape(str(s), quote=True)
D = json.load(open('nguon/tu-sach/sach.json', encoding='utf-8'))
TEN_CD = {c['ma']: c['ten'] for c in D['chu_de']}
S = D['sach']
ids = [s['id'] for s in S]
assert len(ids) == len(set(ids)), 'trùng id sách'
so = lambda n: f'{n:,}'.replace(',', '.')
for s in S:
    assert s['cd'] in TEN_CD and all(s.get(k) for k in ('id', 'ten', 'goc', 'tg', 'y', 'the')), 'thiếu mục: ' + s.get('id', '?')
    d = pathlib.Path('tu-sach/sach') / s['id']
    s['ml'] = json.loads((d / 'muc-luc.json').read_text(encoding='utf-8'))
    s['vi'] = sorted(int(f.stem[3:]) for f in d.glob('vi-*.html'))
    assert all(1 <= n <= len(s['ml']) for n in s['vi']), 'bản dịch lạc chương: ' + s['id']
S.sort(key=lambda s: -s['luot'])          # nghe nhiều đứng trước
KE = [s for s in S if s['ke']]
assert len(KE) == 12, 'kệ phải đủ 12 cuốn'
nguon = lambda n: f"github.com/{'standardebooks' if n['kieu'] == 'se' else 'GITenberg'}/{n['kho']}"
json.dump([{'id': s['id'], 'ten': s['ten'], 'goc': s['goc'], 'tg': s['tg'], 'nghe': s['nghe'], 'vi': s['vi'], 'nguon': nguon(s['nhap'])} for s in S],
          open('tu-sach/sach/danh-muc.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

doc = lambda s: f'/tu-sach/doc/?s={s["id"]}' + (f'&c={s["vi"][0]}&n=vi' if s['vi'] else '')
def nut(s):
    ra = f'<a class="doc" href="{doc(s)}">{"Đọc tiếng Việt" if s["vi"] else "Đọc"}</a>'
    if s['vi']:
        ra += f'<a href="/tu-sach/doc/?s={s["id"]}&amp;n=en">Bản tiếng Anh</a>'
    if s['nghe']:
        ra += f'<a href="/tu-sach/doc/?s={s["id"]}&amp;nghe=1">Nghe</a>'
    return f'<p class="mo">{ra}</p>'

CU = '<svg class="cu" aria-hidden="true" viewBox="0 0 116 140"><path d="M22 34 34 8l18 16h12L82 8l12 26v62a36 36 0 0 1-72 0z" fill="#8a5a34"/><ellipse cx="58" cy="98" rx="24" ry="30" fill="#f0c987"/><circle cx="42" cy="48" r="17" fill="#fff"/><circle cx="74" cy="48" r="17" fill="#fff"/><circle cx="44" cy="49" r="8" fill="#17302a"/><circle cx="72" cy="49" r="8" fill="#17302a"/><path d="m52 62 6 11 6-11z" fill="#e0a526"/><path d="M40 130v10m10-10v10m16-10v10m10-10v10" stroke="#e0a526" stroke-width="5"/></svg>'

ke = ''
for c in D['chu_de']:
    gay = ''.join(f'<button type="button" class="gay c{n % 3}" data-id="{s["id"]}" aria-pressed="false" aria-controls="dang-mo" aria-label="{e(s["ten"])}, {e(s["tg"])}"><span>{e(s.get("gay", s["ten"]))}</span></button>'
                  for n, s in enumerate(x for x in KE if x['cd'] == c['ma']))
    ke += f'<div class="ngan {c["ma"]}"><div class="day">{gay}</div><p>{e(c["ten"])}</p></div>'
ke += CU

def the_html(s):
    nhan = (['Có tiếng Việt'] if s['vi'] else []) + (['Có sách nói'] if s['nghe'] else []) + s['the']
    luot = f'<p class="luot">Sách nói: {so(s["luot"])} lượt tải</p>' if s['luot'] else ''
    return (f'<article class="the {s["cd"]}" id="{s["id"]}" data-cd="{s["cd"]}" data-nhan="{e("|".join(nhan))}">'
            f'<p class="cd">{e(TEN_CD[s["cd"]])}</p><h3>{e(s["ten"])}</h3><p class="goc" lang="en">{e(s["goc"])}</p><p class="tg">{e(s["tg"])}</p>'
            f'<p class="y">{e(s["y"])}</p><p class="nhan">{e(" · ".join(s["the"]))}</p>{luot}{nut(s)}</article>\n')
the = ''.join(map(the_html, S))
nhieu = lambda ds: ''.join(f'<button type="button" data-{k}="{e(v)}" aria-pressed="false">{e(t)}</button>' for k, v, t in ds)
loc = nhieu([('cd', c['ma'], c['ten']) for c in D['chu_de']])
dem = collections.Counter(t for s in S for t in s['the'])
loc_the = nhieu([('nhan', t, t) for t in ['Có tiếng Việt', 'Có sách nói'] + [t for t, _ in dem.most_common()]])
dau = next(s for s in S if s['cd'] == D['chu_de'][0]['ma'] and s['ke'])
MO_TA = 'Đọc và nghe miễn phí sách kinh điển về tâm lý, kỹ năng sống, kinh tế và quản trị.'
v = lambda *f: hashlib.sha256(b''.join(open(x, 'rb').read() for x in f)).hexdigest()[:8]
v1 = v('tu-sach/trang.css', 'tu-sach/trang.js')

open('tu-sach/index.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="utf-8">
<title>Đặng Ngọc Sơn: tủ sách</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{MO_TA}">
<meta name="theme-color" content="#e4ece7">
<link rel="canonical" href="https://dangngocson.com/tu-sach/">
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">
<meta property="og:title" content="Đặng Ngọc Sơn: tủ sách"><meta property="og:description" content="{MO_TA}">
<meta property="og:url" content="https://dangngocson.com/tu-sach/">
<meta property="og:image" content="https://dangngocson.com/tu-sach/anh/chia-se.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Đặng Ngọc Sơn"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="/tu-sach/bieu-tuong.svg">
<link rel="stylesheet" href="/tu-sach/trang.css?v={v1}">
<script>(function(){{var r=document.documentElement,v;try{{v=localStorage.getItem('pho-nen')}}catch(e){{}}
if(!v)v=window.matchMedia&&matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';r.setAttribute('data-theme',v);r.className='js'}})()</script>
</head>
<body>
<a class="bo-qua" href="#noi-dung">Tới nội dung</a>
<header class="bo dau"><a class="hieu" href="/">Đặng Ngọc Sơn</a>
<nav aria-label="Chính"><a href="#tu-sach">Tủ sách</a><a href="/bevuihoc/">Cú Học Giỏi</a><a href="/vibe-code/">Vibe code</a>
<button id="den" type="button"><span class="sang">Bản tối</span><span class="toi">Bản sáng</span></button></nav></header>
<main id="noi-dung" class="bo">
<section class="mo-dau"><img class="chan-dung" src="/tu-sach/anh/son.webp" width="480" height="480" alt="Đặng Ngọc Sơn"><div><h1>Sách hay, mở ra đọc ngay.</h1>
<p>Đọc và nghe miễn phí sách kinh điển về tâm lý, kỹ năng sống, kinh tế và quản trị.<span class="chi-js"> Rút một cuốn xuống để mở.</span></p></div></section>
<section class="chi-js" aria-label="Kệ sách">
<div class="ke">{ke}</div>
<div class="dang-mo" id="dang-mo" aria-live="polite"><div><p class="cd">{e(TEN_CD[dau["cd"]])}</p><h2>{e(dau["ten"])}</h2><p class="tg">{e(dau["tg"])}</p></div>
<div><p class="y">{e(dau["y"])}</p>{nut(dau)}</div></div>
</section>
<section id="tu-sach" class="tu"><h2>Kho sách ({len(S)} cuốn)</h2>
<div class="chi-js cong-cu"><label class="an" for="q">Tìm sách</label><input id="q" type="search" placeholder="Tìm theo tên sách, tác giả, nội dung" autocomplete="off">
<div class="loc" role="group" aria-label="Lĩnh vực">{loc}</div>
<div class="loc nho-loc" role="group" aria-label="Chủ đề, chọn được nhiều">{loc_the}</div>
<p class="dem"><span id="so" aria-live="polite">{len(S)} cuốn</span> <button type="button" id="bo-loc" hidden>Bỏ lọc</button></p></div>
<div class="luoi">
{the}</div>
<p id="trong" hidden>Chưa có cuốn nào khớp. Bạn bỏ bớt một chủ đề thử nhé.</p>
<p class="nho">Sách trong kho đã hết bản quyền. Toàn văn lấy từ Standard Ebooks và Project Gutenberg, sách nói từ LibriVox. Bản tiếng Việt do máy dịch, có thể còn sai sót. Thứ tự xếp theo lượt tải sách nói trên Internet Archive (29/12/2026).</p></section>
<section class="lam" aria-label="Dự án">
<div class="cu-hoc"><h2>Cú Học Giỏi</h2><p>Ứng dụng ôn Toán, Tiếng Việt, Tiếng Anh cho học sinh lớp 1 đến lớp 5.</p>
<p class="nut"><a href="/bevuihoc/">Học trên web</a><a href="/ung-dung/cu-hoc-gioi/">Xem và tải ứng dụng</a></p></div>
<a class="vibe" href="/vibe-code/"><h2>Vibe code</h2><p>Tổng hợp dự án làm bằng AI trên GitHub, cập nhật hằng ngày.</p><strong>Xem danh sách</strong></a>
</section>
</main>
<footer class="bo chan"><span>Đặng Ngọc Sơn</span><a href="mailto:sondn3105@gmail.com">sondn3105@gmail.com</a><a href="https://github.com/dangngocson31">github.com/dangngocson31</a></footer>
<script src="/tu-sach/trang.js?v={v1}"></script>
</body>
</html>
''')
print(f'Tủ sách: {len(S)} cuốn, {sum(len(s["ml"]) for s in S)} chương, {sum(len(s["vi"]) for s in S)} chương tiếng Việt')
