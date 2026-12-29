#!/usr/bin/env python3
"""Chuyển toàn văn sách đã hết bản quyền thành các chương HTML sạch cho trang đọc.

Nguồn là các kho công khai trên GitHub ghi trong sach.json (mục "nguon"):
  - Standard Ebooks (CC0): github.com/standardebooks/...
  - GITenberg (bản sao Project Gutenberg): github.com/GITenberg/...
Clone các kho cần dùng vào một thư mục tạm (ngoài kho web) rồi chạy:
  python3 -I nguon/tu-sach/nhap-sach.py /tmp/sach
Trong đó /tmp/sach/se/<tên kho> và /tmp/sach/git/<tên kho>.
Kết quả: tu-sach/sach/<id>/<n>.html và muc-luc.json. Bản dịch vi-<n>.html không bị đụng tới."""
import html, json, pathlib, re, sys
from bs4 import BeautifulSoup, NavigableString, Comment

GOC = pathlib.Path(__file__).resolve().parents[2]
NGUON = pathlib.Path(sys.argv[1])
D = json.load(open(GOC / 'nguon/tu-sach/sach.json', encoding='utf-8'))
GIU = {'p', 'h2', 'h3', 'h4', 'h5', 'h6', 'blockquote', 'ul', 'ol', 'li', 'em', 'i', 'b', 'strong', 'br', 'hr', 'table', 'tr', 'td', 'th', 'sup', 'sub'}
BO_TEP = {'titlepage', 'imprint', 'colophon', 'uncopyright', 'halftitlepage', 'endnotes', 'bibliography', 'loi', 'list-of-illustrations'}


def sach_the(n):
    """Chỉ giữ thẻ trong danh sách trắng, bỏ mọi thuộc tính."""
    if isinstance(n, Comment):
        return ''
    if isinstance(n, NavigableString):
        return html.escape(str(n), quote=False)
    loai = str(n.get('epub:type', ''))
    if n.name in ('script', 'style', 'img', 'svg') or 'noteref' in loai or 'pagenum' in n.get('class', []):
        return ''
    trong = ''.join(sach_the(c) for c in n.children)
    if n.name == 'a' and re.fullmatch(r'\s*\[?\d+\]?\s*', n.get_text() or ''):
        return ''
    if n.name in ('br', 'hr'):
        return f'<{n.name}>'
    return f'<{n.name}>{trong}</{n.name}>' if n.name in GIU else trong


def so_tu(h):
    return len(re.sub('<[^>]+>', ' ', h).split())


def doc_se(kho):
    goc = NGUON / 'se' / kho / 'src/epub'
    opf = (goc / 'content.opf').read_text(encoding='utf-8')
    ra, cho = [], ''
    for ten in re.findall(r'<itemref idref="([^"]+)"', opf):
        if ten.rsplit('.', 1)[0] in BO_TEP:
            continue
        s = BeautifulSoup((goc / 'text' / ten).read_text(encoding='utf-8'), 'xml')
        t = ' '.join(s.title.get_text().split())
        h = ''.join(sach_the(c) for c in s.body.children).strip()
        if so_tu(h) < 80:      # trang lót: ghép vào chương sau
            cho += h
            continue
        ra.append((t, cho + h))
        cho = ''
    if cho and ra:             # trang cuối ngắn (lời bạt): nối vào chương cuối
        ra[-1] = (ra[-1][0], ra[-1][1] + cho)
    return ra


def doan_van(dong):
    ra = []
    van = '\n'.join(dong)
    # chú thích chen giữa bài: tách thành khối riêng, ghi rõ là chú thích
    van = re.sub(r'\[\*?Footnote:(.*?)\]', lambda m: f'\n\n@@CHU {m.group(1)}\n\n', van, flags=re.S)
    van = re.sub(r'\[Illustration:\s*(FIGURE \d+)[^\]]*\]', lambda m: f'({m.group(1).capitalize()} is not shown here.)', van)
    for khoi in re.split(r'\n\s*\n', van):
        if len(re.findall(r'(?m)^.*\S {3,}[$\d]', khoi)) >= 3:      # bảng số canh cột: giữ nguyên khoảng trắng
            ra.append(f'<pre>{html.escape(khoi.strip(chr(10)), quote=False)}</pre>')
            continue
        khoi = ' '.join(khoi.split())
        if re.fullmatch(r'#TALKS TO (STUDENTS|TEACHERS)#', khoi):
            continue
        khoi = re.sub(r'#([^#]+)#', r'\1', khoi)
        if khoi.startswith('@@CHU '):
            ra.append(f'<blockquote><p>Note: {html.escape(khoi[6:], quote=False)}</p></blockquote>')
            continue
        if not khoi or re.fullmatch(r'[IVXL]+\.?|\*( ?\*)*|CHAPTER [IVX]+', khoi):
            continue
        h = re.sub(r'_([^_]+)_', r'<em>\1</em>', html.escape(khoi, quote=False))
        ra.append(f'<h3>{h}</h3>' if len(khoi) < 70 and khoi.isupper() else f'<p>{h}</p>')
    return '\n'.join(ra)


def doc_txt(kho, tep, chuong):
    dong = (NGUON / 'git' / kho / tep).read_text(encoding='utf-8', errors='replace').replace('\r', '').split('\n')
    het = next(i for i, d in enumerate(dong) if re.match(r'(\*\*\* ?END|End of (the )?Project Gutenberg)', d))
    ra = []
    for k, (bat_dau, ten) in enumerate(chuong):
        cuoi = chuong[k + 1][0] - 1 if k + 1 < len(chuong) else het
        than = dong[bat_dau:cuoi]           # bat_dau là số dòng của đầu đề (đếm từ 1): bỏ chính đầu đề
        ra.append((ten, doan_van(than)))
    return ra


def doc_html(kho, tep, bo):
    s = BeautifulSoup((NGUON / 'git' / kho / tep).read_bytes(), 'lxml')
    for x in s.select('.pagenum, .foot, .footnote, .footnotes, img'):
        x.decompose()
    ra, ten, than = [], None, []
    def chot():
        if ten and not any(ten.lower().startswith(b) for b in bo) and than:
            ra.append((ten, '\n'.join(than)))
    for x in s.body.find_all(['h2', 'h3', 'p', 'blockquote', 'ul', 'ol', 'table']):
        if x.find_parent(['p', 'blockquote', 'ul', 'ol', 'table']):
            continue
        if x.name == 'h2':
            chot()
            ten, than = ' '.join(x.get_text(' ').split()).rstrip('.'), []
        elif ten:
            h = sach_the(x).strip()
            if so_tu(h) and x.get_text().strip().strip('.').lower() != 'contents':
                than.append(h)
    chot()
    return ra


def chia(chuong, toi_da=8000, muc=6000):
    """Chương quá dài thì chia phần để điện thoại tải nhanh."""
    ra = []
    for t, h in chuong:
        if so_tu(h) <= toi_da:
            ra.append((t, h))
            continue
        khoi = [str(k) for k in BeautifulSoup(h, 'html.parser').contents if str(k).strip()]
        phan, n = [[]], 0
        for k in khoi:
            if n >= muc:
                phan.append([])
                n = 0
            phan[-1].append(k)
            n += so_tu(k)
        if len(phan) > 1 and so_tu(''.join(phan[-1])) < 1500:
            cuoi_cung = phan.pop()
            phan[-1] += cuoi_cung
        ra += [(f'{t} (phần {i + 1})' if len(phan) > 1 else t, '\n'.join(p)) for i, p in enumerate(phan)]
    return ra


for s in D['sach']:
    n = s['nhap']
    if n['kieu'] == 'se':
        chuong = doc_se(n['kho'])
    elif n['kieu'] == 'txt':
        chuong = doc_txt(n['kho'], n['tep'], n['chuong'])
    else:
        chuong = doc_html(n['kho'], n['tep'], n['bo'])
    chuong = chia(chuong)
    assert chuong and all(so_tu(h) > 30 for _, h in chuong), f"{s['id']}: chương rỗng {[t for t, h in chuong if so_tu(h) <= 30]}"
    d = GOC / 'tu-sach/sach' / s['id']
    d.mkdir(parents=True, exist_ok=True)
    for cu in d.glob('[0-9]*.html'):
        cu.unlink()
    for i, (_, h) in enumerate(chuong, 1):
        (d / f'{i}.html').write_text(h + '\n', encoding='utf-8')
    (d / 'muc-luc.json').write_text(json.dumps([{'t': t, 'w': so_tu(h)} for t, h in chuong], ensure_ascii=False), encoding='utf-8')
    print(f"{s['id']:28} {len(chuong):3} chương {sum(so_tu(h) for _, h in chuong):7} từ")
