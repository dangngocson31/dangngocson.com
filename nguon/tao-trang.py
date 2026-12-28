#!/usr/bin/env python3
"""Dựng trang Phố Ứng Dụng từ nội dung (nguon/ung-dung/*.json) và bản phát hành trên GitHub.
  python3 nguon/tao-trang.py              lấy dữ liệu mới rồi dựng
  python3 nguon/tao-trang.py --tai-cho    dựng từ dữ liệu đã lưu, không cần mạng
Nội dung lấy theo thứ tự: tệp gioi-thieu.json trong kho ứng dụng, không có thì dùng tệp trong nguon/ung-dung/."""
import datetime, glob, html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
GOC = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(GOC)
CHU, WEB = 'future-edu-vn', 'https://dangngocson.com/ung-dung/'
LUU = 'nguon/phat-hanh.json'
MAU = [('#f6bd3a', '#1d2433'), ('#1c7f86', '#ffffff'), ('#c9301c', '#ffffff'), ('#3563c4', '#ffffff'), ('#f3a9a0', '#1d2433')]
e = lambda s: html.escape(str(s), quote=True)

# ---------- lấy dữ liệu ----------
def tai(url, toi_da=3_000_000):
    h = {'User-Agent': 'pho-ung-dung'}
    if url.startswith('https://api.github.com/') and os.environ.get('GITHUB_TOKEN'): h['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
    for lan in range(4):  # GitHub thỉnh thoảng báo 5xx thoáng qua
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=30) as r:
                d = r.read(toi_da + 1)
            break
        except urllib.error.HTTPError as x:
            if x.code < 500 or lan == 3: raise
        time.sleep(5 * 3 ** lan)
    if len(d) > toi_da: raise ValueError('tệp quá lớn: ' + url)
    return d
def tai_hoac_khong(url, **k):
    try: return tai(url, **k)
    except urllib.error.HTTPError as x:
        if x.code == 404: return None
        raise
def kiem(a, nguon):
    """Nội dung sai cấu trúc thì dừng, không đưa trang hỏng lên web."""
    for k in ('id', 'ten', 'viec', 'mo_ta', 'may'):
        if not isinstance(a.get(k), str) or not a[k].strip(): raise ValueError(f'{nguon}: thiếu mục "{k}"')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', a['id']) or a['id'] in ('anh', 'font'): raise ValueError(f'{nguon}: id chỉ gồm chữ thường, số, gạch nối')
    for n in ('chuc_nang', 'huong_dan'):
        for x in a.get(n, []):
            if not x.get('ten') or not isinstance(x.get('muc' if n == 'chuc_nang' else 'buoc'), list): raise ValueError(f'{nguon}: mục "{n}" sai cấu trúc')
    for x in a.get('cai_dat', []):
        if not x.get('may') or not x.get('ten') or not x.get('buoc') or any(not b.get('ten') or not isinstance(b.get('chu'), list) for b in x['buoc']): raise ValueError(f'{nguon}: mục "cai_dat" sai cấu trúc')
    if any(not isinstance(x, str) or not x.strip() for kv in a.get('dang_lam', {}).items() for x in kv): raise ValueError(f'{nguon}: mục "dang_lam" sai cấu trúc')
    for t in a.get('tai', []): re.compile(t.get('tep', '')); re.compile(t.get('the', ''))
    w = a.get('mo_web')
    if w and not str(w.get('link', '')).startswith('https://'): raise ValueError(f'{nguon}: mo_web phải là https')
    return a
def chu(a): return a.get('chu', CHU)  # kho đã chuyển sang tổ chức khác thì khai "chu"
def anh_ve(a, kho, nhanh):
    """Chép logo và ảnh màn hình từ kho ứng dụng về web."""
    def mot(p, ten, tran):
        duoi = os.path.splitext(p)[1].lower()
        if duoi not in ('.png', '.jpg', '.jpeg', '.webp'): raise ValueError(f'{kho}: ảnh {p} phải là png, jpg hoặc webp')
        d = tai(f'https://raw.githubusercontent.com/{chu(a)}/{kho}/{nhanh}/{urllib.parse.quote(p)}', tran); r = f'anh/{ten}{duoi}'
        os.makedirs(os.path.dirname('ung-dung/' + r), exist_ok=True); open('ung-dung/' + r, 'wb').write(d); return r
    if a.get('logo'): a['logo'] = mot(a['logo'], a['id'], 600_000)
    for c in a.get('cai_dat', []):
        for i, x in enumerate(c['buoc'], 1):
            if x.get('hinh'): x['hinh'] = mot(x['hinh'], f"{a['id']}/cai-{re.sub('[^a-z]', '', c['may'].lower())}-{i}", 600_000)
    for i, x in enumerate(a.get('anh', []), 1): x['tep'] = mot(x['tep'], f"{a['id']}/kho-{i}", 1_500_000)

def cap_nhat():
    noi = {json.load(open(f))['id']: json.load(open(f)) for f in glob.glob('nguon/ung-dung/*.json')}
    cu = json.load(open(LUU)) if os.path.exists(LUU) else {}
    theo_kho = {}; nhanh = {}
    for so_huu in (CHU, 'vivuzo'):
        for r in json.loads(tai(f'https://api.github.com/users/{so_huu}/repos?per_page=100')):
            if r['private'] or r.get('archived'): continue
            k, b = r['name'], r['default_branch']
            if so_huu == CHU: nhanh[k] = b
            t = tai_hoac_khong(f'https://raw.githubusercontent.com/{so_huu}/{k}/{b}/gioi-thieu.json', toi_da=200_000)
            if not t: continue
            try:
                a = kiem(json.loads(t), k); a['kho'] = k
                if so_huu != CHU: a['chu'] = so_huu
                anh_ve(a, k, b)
            except Exception as x: print(f'::error::{k}/gioi-thieu.json: {x}'); LOI.append(k); continue
            theo_kho[a['id']] = a; os.makedirs('nguon/ung-dung', exist_ok=True)
            json.dump(a, open(f"nguon/ung-dung/{a['id']}.json", 'w'), ensure_ascii=False, indent=1)
    noi.update(theo_kho); moi = {}
    for a in noi.values():
        k = a.get('kho')
        if chu(a) == CHU and k not in nhanh: moi[k] = cu.get(k, []); continue
        ds = json.loads(tai(f'https://api.github.com/repos/{chu(a)}/{k}/releases?per_page=30'))
        moi[k] = [dict(the=r['tag_name'], ngay=r['published_at'], noi_dung=(r['body'] or '')[:6000], tep=[dict(ten=x['name'], co=x['size'], link=x['browser_download_url']) for x in r['assets']]) for r in ds if not r['draft'] and not r['prerelease']]
    json.dump(moi, open(LUU, 'w'), ensure_ascii=False, indent=1, sort_keys=True)

# ---------- hiểu bản phát hành ----------
def so(t): m = re.search(r'\d+(?:\.\d+)*', t); return m.group(0) if m else t
def ngay(s): d = datetime.datetime.fromisoformat(s.replace('Z', '+00:00')) + datetime.timedelta(hours=7); return d.strftime('%d/%m/%Y')
def nang(b): return f'{b/1e6:.1f} MB'.replace('.', ',') if b >= 1e6 else f'{max(1, round(b/1e3))} KB'
def co_gi_moi(t):
    m = re.search(r'<!--moi-->(.*?)<!--/moi-->', t, re.S)
    if m: t = m.group(1)
    else: t = re.split(r'\n\s*\n(?=[^-*\s])|SHA-256', re.sub(r'^\s*#+ .*\n', '', t.strip()))[0]
    l = [x.strip()[2:].strip() for x in t.splitlines() if x.strip()[:2] in ('- ', '* ')] or [x.strip() for x in re.split(r'(?<=\.)\s+', t.strip()) if x.strip()]
    return [re.sub(r'[`*]', '', x) for x in l][:12]
MAC_DINH = [dict(may='Android', the='', tep=r'\.apk$'), dict(may='Windows', the='', tep=r'\.(exe|msi)$')]
def ban_tai(a, ph):
    kq = []
    for t in a.get('tai') or MAC_DINH:
        for r in sorted(ph.get(a.get('kho'), []), key=lambda r: r['ngay'], reverse=True):
            if not re.search(t.get('the', ''), r['the']): continue
            f = next((x for x in r['tep'] if re.search(t['tep'], x['ten'], re.I) and x['link'].startswith(f'https://github.com/{chu(a)}/')), None)
            if f: kq.append(dict(luc=r['ngay'], may=t['may'], so=so(r['the']), ngay=ngay(r['ngay']), nang=nang(f['co']), link=f['link'], moi=co_gi_moi(r['noi_dung']))); break
    return kq

def tam_dung(a):
    """Máy khai trong "dang_lam" thì không đưa nút tải, dòng thiết bị và hướng dẫn cài lên trang, kể cả khi bản phát hành có tệp."""
    d = a.get('dang_lam')
    if not d: return a
    a['tai'] = [t for t in a.get('tai') or MAC_DINH if t['may'] not in d]
    a['may_them'] = {m: t for m, t in a.get('may_them', {}).items() if m not in d}
    a['cai_dat'] = [c for c in a.get('cai_dat', []) if c['may'] not in d]
    return a
def dang_lam(a, dai=False):
    return ''.join(f'<span class="dl"><b>{e("iPhone, iPad" if m == "iPhone" else m)}: đang phát triển</b>' + (f'<br>{e(t)}' if dai else '') + '</span>' for m, t in a.get('dang_lam', {}).items())

# ---------- dựng trang ----------
DAU = '''<!DOCTYPE html>
<html lang="vi" data-theme="light">
<head>
<meta charset="utf-8">
<title>{tieu_de}</title>
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="description" content="{mo_ta}">
<meta name="theme-color" content="#a9dfe6">
<link rel="canonical" href="{link}">
<meta property="og:type" content="website"><meta property="og:locale" content="vi_VN">
<meta property="og:title" content="{tieu_de}"><meta property="og:description" content="{mo_ta}">
<meta property="og:url" content="{link}"><meta property="og:image" content="{web}anh/chia-se.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/svg+xml" href="{g}anh/bieu-tuong.svg">
<link rel="stylesheet" href="{g}trang.css?v={v}">
<script>(function(){{var r=document.documentElement,v;try{{v=localStorage.getItem('pho-nen')}}catch(e){{}}
if(!v)v=window.matchMedia&&matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';r.setAttribute('data-theme',v);
if(/TV|BRAVIA|Tizen.*(TV|Large)|Web0S|webOS|NetCast|HbbTV|VIDAA|AFT[A-Z]|MiTV|MIBOX|CrKey|Viera|Roku/i.test(navigator.userAgent)&&!/Mobile Safari.*(Pixel|SM-)/.test(navigator.userAgent)||/[?&]tv/.test(location.search))r.className+=' tv'}})()</script>
</head>
<body class="{lop}">
<a class="bo-qua" href="#noi-dung">Tới nội dung chính</a>
'''
NAV = '''<header class="dau le"><nav class="bo" aria-label="Chính"><a class="hieu" href="{g}">Phố Ứng Dụng</a>
<a href="{g}#ung-dung" aria-current="true">Ứng dụng</a><a href="{g}#cach-lam">Đôi lời</a><a href="/vibe-code/">Vibe code</a><a href="#lien-he">Liên hệ</a>
<button id="den" type="button"><span class="sang">Lên đèn</span><span class="toi">Trời sáng</span></button></nav></header>
'''
CUOI = '''<footer id="lien-he" class="chan le"><div class="bo"><strong class="hieu">Phố Ứng Dụng</strong><span class="giua">Phát triển: Đặng Ngọc Sơn</span>
<a href="mailto:sondn3105@gmail.com">sondn3105@gmail.com</a><a href="https://github.com/{chu}">github.com/{chu}</a></div></footer>
<script src="{g}trang.js?v={v}"></script>
</body>
</html>
'''
def nut_tai(a, b, ngan=False):
    chu = 'Tải ' if ngan else 'Tải cho '
    n = ''.join(f'<a class="chinh" data-may="{e(x["may"])}" data-luc="{x["luc"]}" href="{e(x["link"])}">{chu}{e(x["may"])}</a>' for x in b)
    if a.get('mo_web'): n += f'<a class="{"chinh" if not b else "phu"}" href="{e(a["mo_web"]["link"])}">{e(a["mo_web"]["nhan"])}</a>'
    d = json.dumps([[t['may'], t.get('the', ''), t['tep']] for t in a.get('tai') or MAC_DINH], ensure_ascii=False)
    return f'<div class="nut" data-kho="{e(a.get("kho", ""))}" data-so-huu="{e(a.get("chu", CHU))}" data-tai="{e(d)}" data-chu="{chu}">{n or "<span class=cho>Đang thử nghiệm</span>"}</div>'
def ds(l, the='ul'): return f'<{the}>' + ''.join(f'<li>{e(x)}</li>' for x in l) + f'</{the}>'
def o(l, k): return f'<div class="cot c{len(l)}">' + ''.join(f'<div class="o"><h3>{e(x["ten"])}</h3>{ds(x[k], "ul" if k == "muc" else "ol")}</div>' for x in l) + '</div>'
def muc(t, n, them='', id='', nut=''): return f'<section class="muc le"{f" id={id}" if id else ""}><div class="bo"><div class="dong"><h2>{t}</h2>{nut}</div>{n}{them}</div></section>\n'
def buoc(l): return '<div class="xep">' + ''.join(f'<details class="o"{" open" if i == 0 else ""}><summary><h3>{e(x["ten"])}</h3></summary>{ds(x["buoc"], "ol")}</details>' for i, x in enumerate(l)) + '</div>'

def an(may, b): return f' data-can="{e(may)}"' + ('' if any(x['may'] == may for x in b) else ' hidden')
def cai_hinh(c, b, g):
    """Hướng dẫn cài có hình cho một loại máy. Máy đó chưa có bản tải thì ẩn, trang.js tự hiện khi thấy bản mới."""
    n = ''
    for i, x in enumerate(c['buoc'], 1):
        h = ''
        if x.get('hinh'): w, k = kich('ung-dung/' + x['hinh']); h = f'<img src="{g}{e(x["hinh"])}" width="{w}" height="{k}" alt="{e(x.get("ta", ""))}" loading="lazy">'
        n += f'<li class="o">{h}<div><h3><span>Bước {i}</span> {e(x["ten"])}</h3>{ds(x["chu"])}</div></li>'
    return f'<section class="muc le" id="cai-{re.sub("[^a-z]", "", c["may"].lower())}"{an(c["may"], b)}><div class="bo"><h2>{e(c["ten"])}</h2>' + (f'<p class="dan">{e(c["dan"])}</p>' if c.get('dan') else '') + f'<ol class="tung-buoc">{n}</ol>' + (o(c['khac'], 'muc') if c.get('khac') else '') + (f'<p class="nho">{e(c["ghi_chu"])}</p>' if c.get('ghi_chu') else '') + '</div></section>\n'

def chi_tiet(a, b, tat_ca, v):
    import segno
    g = '../'; link = f'{WEB}{a["id"]}/'
    h = DAU.format(tieu_de=e(f'{a["ten"]}: {a["viec"][0].lower() + a["viec"][1:]}'), mo_ta=e(a['mo_ta']), link=link, web=WEB, g=g, v=v, lop='trang2') + NAV.format(g=g)
    ban = ' · '.join(f'{x["may"]} {x["so"]}, {x["ngay"]}, {x["nang"]}' for x in b)
    qr = f'<div class="qr">{segno.make(link, error="m").svg_inline(border=2, omitsize=True)}<span>Quét bằng điện thoại để mở trang này</span></div>'
    them_may = ''.join(f'<span{an(m, b)}><br>{e(t)}. <a href="#cai-{re.sub("[^a-z]", "", m.lower())}">Xem cách cài</a></span>' for m, t in a.get('may_them', {}).items())
    logo = f'<img src="{g}{e(a["logo"])}" alt="">' if a.get('logo') else ''
    kt = [(x, kich('ung-dung/' + x['tep'])) for x in a.get('anh', [])]; ngang = sum(w > c for _, (w, c) in kt) * 2 > len(kt)
    ngo = f'<img class="ngo" src="{g}{e(kt[0][0]["tep"])}" width="{kt[0][1][0]}" height="{kt[0][1][1]}" alt="">' if kt and not ngang else ''
    h += f'''<main id="noi-dung"><section class="mat le"><div class="bo"><a class="lui" href="{g}#{a['id']}">‹ Về phố</a><div class="hai"><div class="tom">
<div class="ten">{logo}<h1>{e(a['ten'])}</h1></div><p class="viec">{e(a['viec'])}</p><p>{e(a.get('gioi_thieu') or a['mo_ta'])}</p><div id="tai">{nut_tai(a, b)}
<p class="ban">{e(a['may'])}{them_may}<span class="bm" data-dai="1">{'<br>Bản mới nhất: ' + e(ban) if ban else ''}</span></p>{dang_lam(a, True)}</div></div>{ngo}{qr}</div></div></section>
'''
    m = [dict(ten=f'{x["may"]} {x["so"]} · {x["ngay"]}', muc=x['moi']) for x in b if x['moi']]
    ml = [(i, t) for i, t, co in (('chuc-nang', 'Chức năng', a.get('chuc_nang')), ('huong-dan', 'Hướng dẫn', a.get('huong_dan')), *((f'cai-{re.sub("[^a-z]", "", c["may"].lower())}', 'Cài ' + c['may'], c) for c in a.get('cai_dat', [])), ('luu-y', 'Lưu ý', b or a.get('hop_voi') or a.get('luu_y') or not a.get('mo_web')), ('ban-moi', 'Bản mới', m)) if co]
    h += '<nav class="muc-luc le" aria-label="Các phần trong trang"><div class="bo">' + ''.join(f'<a href="#{i}"{an(t[4:], b) if i.startswith("cai-") else ""}>{t}</a>' for i, t in ml) + (f'<a class="ve" href="#tai">{"Tải về" if b else "Mở"}</a>' if b or a.get('mo_web') else '') + '</div></nav>\n'
    if a.get('anh'):
        h += muc('Ứng dụng trông thế nào', f'<div class="anh{" ngang" if ngang else ""}" tabindex="0" role="group" aria-label="Ảnh màn hình">' + ''.join(f'<figure><img src="{g}{e(x["tep"])}" width="{w}" height="{c}" alt="{e(x["ta"])}"{" loading=lazy" if i > 2 else ""}><figcaption>{e(x["ta"])}</figcaption></figure>' for i, (x, (w, c)) in enumerate(kt)) + '</div>', f'<p class="nho">{e(a["ghi_chu_anh"])}</p>' if a.get('ghi_chu_anh') else '', nut='<div class="lat" hidden><button type="button" aria-label="Xem ảnh trước">‹</button><button type="button" aria-label="Xem ảnh tiếp">›</button></div>')
    if a.get('chuc_nang'): h += muc('Làm được gì', o(a['chuc_nang'], 'muc'), id='chuc-nang')
    if a.get('huong_dan'): h += muc('Dùng như thế nào', buoc(a['huong_dan']), id='huong-dan')
    for c in a.get('cai_dat', []): h += cai_hinh(c, b, g)
    cai = []
    if any(x['may'] == 'Android' for x in b): cai.append(dict(ten='Cài trên Android', buoc=['Mở trang này bằng điện thoại, bấm Tải cho Android.', 'Mở tệp vừa tải. Nếu máy hỏi, cho phép trình duyệt cài ứng dụng.', 'Máy có thể cảnh báo vì ứng dụng chưa có trên CH Play. Chỉ cài tệp tải từ trang này.']))
    hop = [dict(ten='Hợp với ai', muc=a['hop_voi'])] if a.get('hop_voi') else []
    lu = (['Ứng dụng đang được thử nghiệm. Khi có bản tải, nút tải nằm ngay đầu trang này.'] if not b and not a.get('mo_web') else []) + a.get('luu_y', [])
    k = [f'<div class="o"><h3>{e(x["ten"])}</h3>{ds(x.get("muc") or x["buoc"], "ul" if "muc" in x else "ol")}</div>' for x in hop + cai + ([dict(ten='Cần biết', muc=lu)] if lu else [])]
    if k: h += muc('Trước khi tải' if b else 'Nên biết trước', f'<div class="cot c{len(k)}">' + ''.join(k) + '</div>', id='luu-y')
    if m: h += muc('Có gì mới', '<div class="moi">' + o(m, 'muc') + '</div>', id='ban-moi')
    h += muc('Ghé nhà khác', '<div class="khac">' + ''.join(f'<a href="{g}{x["id"]}/">' + (f'<img src="{g}{e(x["logo"])}" alt="">' if x.get('logo') else '') + f'{e(x["ten"])}</a>' for x in tat_ca if x is not a) + '</div>')
    return h + '</main>\n' + CUOI.format(g=g, v=v, chu=CHU)

def kich(p):
    d = open(p, 'rb').read()
    if d[:4] == b'RIFF':
        k = d[12:16]
        if k == b'VP8 ': return int.from_bytes(d[26:28], 'little') & 0x3fff, int.from_bytes(d[28:30], 'little') & 0x3fff
        if k == b'VP8L': n = int.from_bytes(d[21:25], 'little'); return (n & 0x3fff) + 1, (n >> 14 & 0x3fff) + 1
        return int.from_bytes(d[24:27], 'little') + 1, int.from_bytes(d[27:30], 'little') + 1
    if d[:4] == b'\x89PNG': return int.from_bytes(d[16:20], 'big'), int.from_bytes(d[20:24], 'big')
    i = 2
    while i < len(d):
        if d[i + 1] in (0xC0, 0xC1, 0xC2): return int.from_bytes(d[i + 7:i + 9], 'big'), int.from_bytes(d[i + 5:i + 7], 'big')
        i += 2 + int.from_bytes(d[i + 2:i + 4], 'big')
    raise ValueError('không đọc được ảnh ' + p)

def trang_chu(A, B, v):
    ta = 'Dọn máy cũ, đóng dấu ảnh, ôn bài cho con, nghe nhạc, dựng video. Những ứng dụng nhỏ, giao diện tiếng Việt.'
    nha = ''
    for i, a in enumerate(A):
        if i and i % 3 == 0: nha += '<i class="via" aria-hidden="true"></i>'
        t = open(f'nguon/nha/{i % 5 + 1}.html').read().replace('{{LINK}}', a['id'] + '/').replace('{{TEN}}', e(a['ten']))
        nha += t.replace('{{LOGO}}', e(a['logo'])) if a.get('logo') else re.sub(r'<image .*?</image>', '', t)
    den = ''.join(f'<span style="background:{c};box-shadow:0 0 1.4rem {c}"></span>' for c in ['#ff6a4d', '#ffd06b'] * 5)
    the = ''
    for i, a in enumerate(A):
        b = B[a['id']]; n, c = MAU[i % 5]; bn = ' · '.join(f'{x["may"]} {x["so"]}' for x in b)
        the += f'''<article class="uv" id="{a['id']}"><h3 style="background:{n};color:{c}">{e(a['ten'])}{f'<img src="{e(a["logo"])}" alt="" width="48" height="48">' if a.get('logo') else ''}</h3>
<div class="ruot"><p><strong>{e(a['viec'])}</strong></p><p>{e(a['mo_ta'])}</p><p class="may">{e(a['may'])}<span class="bm">{'<br>Bản mới nhất: ' + e(bn) if bn else ''}</span>{dang_lam(a)}</p>{nut_tai(a, b, True)}</div><a class="xem" href="{a['id']}/" aria-label="Xem thêm về {e(a['ten'])}: chức năng, hướng dẫn"><span>Xem thêm chức năng, hướng dẫn</span><span aria-hidden="true">›</span></a></article>
'''
    lop = 'the' + {1: ' du1', 2: ' du2'}.get(len(A) % 3, '') + (' le2' if len(A) % 2 else '')
    return DAU.format(tieu_de='Phố Ứng Dụng', mo_ta=e(ta), link=WEB, web=WEB, g='', v=v, lop='') + NAV.format(g='./') + f'''<main id="noi-dung"><section class="pho">{open('nguon/nha/troi.html').read()}
<div class="loi le"><h1>Ứng dụng nhỏ cho việc hằng ngày</h1><p>Dọn máy cũ, đóng dấu ảnh, ôn bài cho con, nghe nhạc, dựng video. Mời bạn dạo một vòng phố.</p></div>
<div class="den toi" aria-hidden="true">{den}</div><div class="cuon"><div class="day">{nha}</div><div class="he"></div></div><div class="duong"></div></section>
<section id="ung-dung" class="muc le"><div class="bo"><h2>Mỗi nhà một nghề</h2><div class="{lop}">
{the}</div></div></section>
<section id="cach-lam" class="ba le"><div class="bo"><h2>Đôi lời với bạn</h2>
<div><h3>Mời bạn dùng thử</h3><p>Những ứng dụng đã có nút tải, bạn cứ tải về dùng thử, thấy hợp thì giữ lại.</p></div>
<div><h3>Vẫn đang hoàn thiện</h3><p>Ứng dụng do một người làm nên khó tránh thiếu sót. Dữ liệu quan trọng, bạn nhớ sao lưu trước cho yên tâm.</p></div>
<div><h3>Rất mong bạn góp ý</h3><p>Gặp lỗi hay muốn có thêm chức năng, bạn nhắn cho Đặng Ngọc Sơn qua email ở cuối trang.</p></div></div></section></main>
''' + CUOI.format(g='', v=v, chu=CHU)

LOI = []
def main():
    if '--tai-cho' not in sys.argv: cap_nhat()
    A = sorted((tam_dung(kiem(json.load(open(f)), f)) for f in glob.glob('nguon/ung-dung/*.json')), key=lambda a: (a.get('thu_tu', 99), a['ten']))
    ph = json.load(open(LUU)); B = {a['id']: ban_tai(a, ph) for a in A}
    import hashlib; v = hashlib.sha256(open('ung-dung/trang.css', 'rb').read() + open('ung-dung/trang.js', 'rb').read()).hexdigest()[:8]
    ra = {'ung-dung/index.html': trang_chu(A, B, v), **{f'ung-dung/{a["id"]}/index.html': chi_tiet(a, B[a['id']], A, v) for a in A}}
    ra['sitemap.xml'] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{WEB}{x}</loc></url>' for x in [''] + [a['id'] + '/' for a in A]) + '<url><loc>https://dangngocson.com/bevuihoc/</loc></url><url><loc>https://dangngocson.com/vibe-code/</loc></url></urlset>\n'
    for p, t in ra.items(): os.makedirs(os.path.dirname(p) or '.', exist_ok=True); open(p, 'w').write(t)
    for a in A: print(a['ten'], '|', ', '.join(f'{x["may"]} {x["so"]}' for x in B[a['id']]) or 'chưa phát hành')
    import runpy; runpy.run_path('nguon/vivuzo/tao.py')['main']()
    if LOI: print('Có kho khai sai gioi-thieu.json: ' + ', '.join(LOI)); sys.exit(3)
main()
