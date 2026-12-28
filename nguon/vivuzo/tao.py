#!/usr/bin/env python3
"""Dựng web Vivuzo bằng 3 thứ tiếng. Chữ ở chu.json, bài chia sẻ cho fanpage ở bai.json; bản tải lấy từ nguon/phat-hanh.json.
Trang thật chạy ở vivuzo.com: xuat.py gọi main(<thư mục>, chuyen=False). tao-trang.py gọi main() để vivuzo/ chỉ còn
trang chuyển hướng sang vivuzo.com (giữ nguyên đường dẫn). Tệp tĩnh (trang.css, font, ảnh) vẫn nằm ở vivuzo/. Không sửa tay vivuzo/**/index.html."""
import html, json, os, re
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hinh as H

GOC_WEB = 'https://vivuzo.com/'
EMAIL = 'sondn3105@gmail.com'
NN = ['vi', 'en', 'id']
# id trong nguon/ung-dung -> (đường dẫn, tên Vivuzo, màu, hình)
APP = {
    'trong-veo': ('play', 'Vivuzo Play', '#6D4AE8', '<path d="M196 156 L372 256 L196 356 Z" fill="#fff" stroke="#fff" stroke-width="36" stroke-linejoin="round"/>'),
    'lien-mach': ('cut', 'Vivuzo Cut', '#C8431F', '<g fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round"><circle cx="170" cy="190" r="46"/><circle cx="170" cy="322" r="46"/><path d="M208 218L384 344M208 294L384 168"/></g>'),
    'ghi-dau': ('stamp', 'Vivuzo Stamp', '#0A6F6C', '<g fill="none" stroke="#fff" stroke-width="28" stroke-linejoin="round"><path d="M118 190H178L206 150H306L334 190H394V366H118Z"/><circle cx="256" cy="274" r="56"/></g>'),
    'nhe-tenh': ('clean', 'Vivuzo Clean', '#1A7A3D', '<path fill="#fff" d="M224 120C240 216 264 240 360 256C264 272 240 296 224 392C208 296 184 272 88 256C184 240 208 216 224 120ZM372 288C379 330 390 341 432 348C390 355 379 366 372 408C365 366 354 355 312 348C354 341 365 330 372 288Z"/>'),
}
e = lambda s: html.escape(str(s), quote=True)

def bieu_tuong(mau, hinh):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><rect width="512" height="512" rx="115" fill="{mau}"/><g transform="translate(46 46) scale(.82)">{hinh}<circle cx="404" cy="108" r="34" fill="#FFC53D"/></g></svg>'
LOGO = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="26" fill="#FF6A45"/><path d="M22 32L42 70C47 80 55 79 59 68C64 54 68 45 74 39" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/><circle cx="80" cy="23" r="8" fill="#FFC53D"/></svg>'
def ban_tai(a, ph):
    """Bản mới nhất cho từng máy, cùng quy tắc với tao-trang.py."""
    kq = []
    for t in a.get('tai') or [dict(may='Android', tep=r'\.apk$'), dict(may='Windows', tep=r'\.(exe|msi)$')]:
        if t['may'] in a.get('dang_lam', {}): continue
        for r in sorted(ph.get(a.get('kho'), []), key=lambda r: r['ngay'], reverse=True):
            if not re.search(t.get('the', ''), r['the']): continue
            f = next((x for x in r['tep'] if re.search(t['tep'], x['ten'], re.I) and x['link'].startswith('https://github.com/')), None)
            if f: kq.append((t['may'], (re.search(r'\d+(\.\d+)*', r['the']) or [r['the']])[0], f['link'])); break
    return kq

def khung(C, nn, duoi, sau, tieu_de, mo_ta, than, anh='chia-se.jpg', cac_nn=NN):
    """duoi: đường dẫn trang trong một ngôn ngữ ('' hoặc 'play/'); sau: số cấp để về gốc vivuzo/."""
    g = '../' * sau or './'; t = C[nn]
    url = lambda n: GOC_WEB + ('' if n == 'vi' else n + '/') + duoi
    doi = ''.join(f'<a href="{g}{"" if n == "vi" else n + "/"}{duoi}" lang="{n}" hreflang="{n}"{" aria-current=true" if n == nn else ""}>{n.upper()}<span class="an"> {C[n]["ten_nn"]}</span></a>' for n in cac_nn)
    nha = g + ('' if nn == 'vi' else nn + '/')
    chuyen = ''.join(f'<a href="{nha}{d}/"{" aria-current=page" if duoi == d + "/" else ""}><img src="{g}anh/{d}.svg" alt="" width="24" height="24">{ten.split()[-1]}</a>' for d, ten, _, _ in APP.values())
    return f'''<!DOCTYPE html>
<html lang="{nn}">
<head>
<meta charset="utf-8">
<title>{e(tieu_de)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(mo_ta)}">
<meta name="theme-color" content="#BDEBFF">
<link rel="canonical" href="{url(nn)}">
{''.join(f'<link rel="alternate" hreflang="{n}" href="{url(n)}">' for n in cac_nn)}
<meta property="og:title" content="{e(tieu_de)}"><meta property="og:description" content="{e(mo_ta)}"><meta property="og:url" content="{url(nn)}"><meta property="og:image" content="{GOC_WEB}anh/{anh}">
<link rel="icon" type="image/svg+xml" href="{g}anh/vivuzo.svg">
<link rel="stylesheet" href="{g}trang.css">
</head>
<body>
<a class="bo-qua" href="#nd">{t['bo_qua']}</a>
<header><a class="hieu" href="{nha}"><img src="{g}anh/vivuzo.svg" alt="" width="36" height="36">vivuzo</a><nav class="nn" aria-label="Language">{doi}</nav><nav class="ds" aria-label="{e(t['ung_dung'])}">{chuyen}</nav></header>
<main id="nd">
{than}
</main>
<footer><p>{t['gop_y']}</p><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></footer>
</body>
</html>
'''

def nut(t, a, b):
    n = ''.join(f'<a class="nut" href="{e(l)}">{t["tai"]} {m} <small>{e(s)}</small></a>' for m, s, l in b)
    return f'<div class="cac-nut">{n or f"<span class=cho>{t["thu"]}</span>"}</div>'

CHUYEN = False  # main() đặt: True thì trang HTML chỉ chuyển sang GOC_WEB

def trang_chuyen(t):
    """Giữ thẻ chia sẻ để liên kết cũ đã đăng vẫn có ảnh xem trước."""
    u = re.search(r'<link rel="canonical" href="([^"]+)"', t)[1]
    giu = '\n'.join(d for d in t.split('</head>')[0].split('\n') if d.startswith(('<meta charset', '<title>', '<meta name="description"', '<link rel="canonical"', '<meta property="og:')))
    return (f'<!DOCTYPE html>\n{re.search(r"<html[^>]*>", t)[0]}\n<head>\n{giu}\n<meta http-equiv="refresh" content="0; url={u}">\n'
            f'<script>location.replace({json.dumps(u)} + location.search + location.hash)</script>\n</head>\n<body>\n<p><a href="{u}">{u}</a></p>\n</body>\n</html>\n')

def ghi(p, t):
    if CHUYEN and p.endswith('.html'): t = trang_chuyen(t)
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'w', encoding='utf-8').write(t)

# Ảnh chụp thật trong ung-dung/anh. Cut, Clean chưa có ảnh sạch thì chỉ dùng hình vẽ, không bịa ảnh màn hình.
ANH = {'ghi-dau': ['trangchu', 'chup', 'baocao', 'album'], 'trong-veo': ['thu-vien', 'can-am']}

def co_anh(p):
    b = open(p, 'rb').read(30)
    if b[12:16] == b'VP8 ': return int.from_bytes(b[26:28], 'little') & 0x3fff, int.from_bytes(b[28:30], 'little') & 0x3fff
    if b[12:16] == b'VP8L': v = int.from_bytes(b[21:25], 'little'); return (v & 0x3fff) + 1, ((v >> 14) & 0x3fff) + 1
    return int.from_bytes(b[24:27], 'little') + 1, int.from_bytes(b[27:30], 'little') + 1

def day_anh(i, ten, g):
    ds = [(x, co_anh(f'ung-dung/anh/{i}/{x}.webp')) for x in ANH.get(i, []) if os.path.exists(f'ung-dung/anh/{i}/{x}.webp')]
    if not ds: return ''
    return f'<div class="man{" ngang" if ds[0][1][0] > ds[0][1][1] else ""}" tabindex="0" role="region" aria-label="{e(ten)}">' + ''.join(f'<img src="{g}../ung-dung/anh/{i}/{x}.webp" alt="{e(ten)} {n}" width="{w}" height="{h}" loading="lazy">' for n, (x, (w, h)) in enumerate(ds, 1)) + '</div>'

def trang_bai(C, A, ph, b):
    """Trang cho từng bài đăng fanpage. Ảnh 1200x630 ở vivuzo/anh/bai/, Facebook lấy làm ảnh xem trước."""
    i = b['app']; d, ten, *_ = APP[i]; cac_nn = [n for n in NN if n in b]
    for nn in cac_nn:
        t, c = C[nn], b[nn]; goc_nn = '' if nn == 'vi' else nn + '/'; s = 2 if nn == 'vi' else 3; g = '../' * s
        anh = f'bai/{b["duong"]}-{nn}.jpg'
        than = f'<section class="mo {d}"><div class="hai"><div><h1>{e(c["ten"])}</h1><p>{e(c["mo_ta"])}</p>{nut(t, A[i], ban_tai(A[i], ph))}<p class="may">{e(C["app"][i][nn]["may"])}</p></div><img class="ve" src="{g}anh/{anh}" alt="" width="1200" height="630"></div></section><div class="trong chi-tiet {d}"><section><h2>{ten}</h2><ul>' + ''.join(f'<li>{e(x)}</li>' for x in c['y']) + f'</ul></section><p><a href="{g}{goc_nn}{d}/">{t["xem"]}: {ten} →</a></p></div>'
        ghi(f'{RA}/{goc_nn}bai/{b["duong"]}/index.html', khung(C, nn, f'bai/{b["duong"]}/', s, f'{c["ten"]} · {ten}', c['mo_ta'], than, anh, cac_nn))

def main(ra='vivuzo', chuyen=True):
    global RA, CHUYEN
    RA, CHUYEN = ra, chuyen
    C = json.load(open('nguon/vivuzo/chu.json', encoding='utf-8'))
    ph = json.load(open('nguon/phat-hanh.json'))
    A = {i: json.load(open(f'nguon/ung-dung/{i}.json', encoding='utf-8')) for i in APP}
    ghi(f'{RA}/anh/vivuzo.svg', LOGO)
    for i, (d, ten, mau, hinh) in APP.items(): ghi(f'{RA}/anh/{d}.svg', bieu_tuong(mau, hinh))
    ghi(f'{RA}/anh/canh.svg', H.canh_chinh(APP))
    for d, *_ in APP.values(): ghi(f'{RA}/anh/canh-{d}.svg', H.canh(d))
    for nn in NN:
        t = C[nn]; goc_nn = '' if nn == 'vi' else nn + '/'; sau = 0 if nn == 'vi' else 1
        g = '../' * sau or './'
        the = ''.join(f'<li class="{d}"><img class="ve" src="{g}anh/canh-{d}.svg" alt="" width="400" height="300"><div class="chu"><h2><img src="{g}anh/{d}.svg" alt="" width="44" height="44"><a href="{d}/">{ten}</a></h2><p class="viec">{e(C["app"][i][nn]["viec"])}</p><p>{e(C["app"][i][nn]["mo_ta"])}</p><p class="may">{e(C["app"][i][nn]["may"])}</p>{nut(t, A[i], ban_tai(A[i], ph))}<a class="xem" href="{d}/">{t["xem"]}<span class="an"> {ten}</span> →</a></div></li>' for i, (d, ten, mau, _) in APP.items())
        than = f'<section class="bia"><h1>{e(t["khau_hieu"])}</h1><p>{e(t["mo_ta_web"])}</p><img src="{g}anh/canh.svg" alt="" width="2400" height="440"></section><section class="trong"><h2 class="an">{t["ung_dung"]}</h2><ul class="the">{the}</ul></section>'
        ghi(f'{RA}/{goc_nn}index.html', khung(C, nn, '', sau, f'Vivuzo · {t["khau_hieu"]}', t['mo_ta_web'], than))
        for i, (d, ten, mau, _) in APP.items():
            a, c = A[i], C['app'][i][nn]; s = sau + 1; g = '../' * s
            ds = lambda k: f'<section class="{k}"><h2>{t[k]}</h2><ul>' + ''.join(f'<li>{e(x)}</li>' for x in c[k]) + '</ul></section>'
            cu = '' if a['ten'] == ten else f'<p class="may">{t["hien_ten"]} <strong>{e(a["ten"])}</strong>.</p>'
            iphone = f'<p class="may">{t["dang_lam"]}</p>' if 'iPhone' in a.get('dang_lam', {}) else ''
            hd = f'<p><a href="{g}../ung-dung/{i}/#huong-dan">{t["huong_dan"]} →</a></p>' if nn == 'vi' else ''
            than = f'<section class="mo {d}"><div class="hai"><div><h1><img src="{g}anh/{d}.svg" alt="" width="56" height="56">{ten}</h1><p class="viec">{e(c["viec"])}</p><p>{e(c["mo_ta"])}</p>{nut(t, a, ban_tai(a, ph))}<p class="may">{e(c["may"])}</p>{iphone}{cu}{hd}</div><img class="ve" src="{g}anh/canh-{d}.svg" alt="" width="400" height="300"></div></section><div class="trong chi-tiet {d}">{day_anh(i, ten, g)}{ds("chuc_nang")}{ds("hop_voi")}{ds("luu_y")}<p><a href="{g}{goc_nn}">← {t["ve"]}</a></p></div>'
            ghi(f'{RA}/{goc_nn}{d}/index.html', khung(C, nn, d + '/', s, f'{ten} · {c["viec"]}', c['mo_ta'], than))
    bai = json.load(open('nguon/vivuzo/bai.json', encoding='utf-8'))
    for b in bai: trang_bai(C, A, ph, b)
    print(f'Vivuzo: {len(NN) * (1 + len(APP))} trang, {len(NN)} ngôn ngữ, {len(bai)} bài chia sẻ')

if __name__ == '__main__':
    os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); main()
