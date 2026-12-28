"""Hình minh họa của web Vivuzo, vẽ bằng SVG. tao.py ghi ra vivuzo/anh/. Toàn hình tự vẽ, không lấy ảnh ngoài."""
NAVY, SAN, XOAI, BIEN, TRANG = '#15204A', '#FF6A45', '#FFC53D', '#12A5A0', '#FFFFFF'

def svg(w, h, than, them=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}"{them}>{than}</svg>'
def troi(i, tren, duoi):
    return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{tren}"/><stop offset="1" stop-color="{duoi}"/></linearGradient></defs>'
def may(x, y, k=1):
    return f'<g transform="translate({x} {y}) scale({k})" fill="#fff"><circle cx="0" cy="0" r="22"/><circle cx="28" cy="-10" r="30"/><circle cx="60" cy="2" r="20"/><rect x="-4" y="0" width="68" height="22" rx="11"/></g>'
def lap_lanh(x, y, r, mau=XOAI):
    a = r * .22
    return f'<path fill="{mau}" d="M{x} {y-r}Q{x+a} {y-a} {x+r} {y}Q{x+a} {y+a} {x} {y+r}Q{x-a} {y+a} {x-r} {y}Q{x-a} {y-a} {x} {y-r}Z"/>'
def not_nhac(x, y, mau, k=1):
    return f'<g transform="translate({x} {y}) scale({k})" fill="{mau}"><ellipse cx="0" cy="30" rx="11" ry="8"/><ellipse cx="34" cy="22" rx="11" ry="8"/><path d="M7 30V-6L45 -16V22H39V-7L13 0V30Z"/></g>'

def bong(x, y, mau, hinh, k=1):
    """Khinh khí cầu mang biểu tượng một ứng dụng."""
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-44 36L-13 88M44 36L13 88" stroke="{NAVY}" stroke-width="2.5" fill="none"/>'
            f'<ellipse cx="0" cy="-8" rx="58" ry="62" fill="{mau}"/><path d="M-30 -60C-48 -40 -50 -2 -38 26" stroke="#ffffff66" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<g transform="translate(-30 -38) scale(.117)">{hinh}</g><rect x="-15" y="86" width="30" height="22" rx="6" fill="#8A4B2A"/></g>')

def canh_chinh(app):
    """Cảnh đầu trang: trời, biển, đồi, con đường và bốn khinh khí cầu."""
    mau_hinh = [(m, h) for _, _, m, h in app.values()]
    vi_tri = [(330, 150, .95), (500, 96, .8), (705, 120, .88), (872, 168, .76)]
    b = ''.join(bong(x, y, m, h, k) for (x, y, k), (m, h) in zip(vi_tri, mau_hinh))
    # rộng 2400 để màn hình rộng chỉ lộ thêm hai bên, không cắt mất trời
    return (svg(2400, 440, troi('t', '#BDEBFF', '#FFF2D8') +
        f'<rect x="-600" width="2400" height="440" fill="url(#t)"/><circle cx="612" cy="236" r="62" fill="{XOAI}"/>'
        f'{may(-430, 110, 1.2)}{may(-130, 70, .8)}{may(1330, 120, .9)}{may(1620, 76, 1.1)}{may(180, 96, 1.1)}{may(960, 80, 1.3)}{may(600, 82, .7)}'
        f'<path fill="#7ED0A8" d="M-600 290C-420 220 -170 215 0 300C110 220 210 215 330 290S560 250 700 290S950 205 1200 285C1380 350 1590 220 1800 280V440H-600Z"/>'
        f'<path fill="#3FB68B" d="M-600 330C-400 280 -160 385 0 340C160 285 290 300 430 345S760 290 900 325S1100 300 1200 320C1400 350 1600 285 1800 325V440H-600Z"/>'
        f'<path fill="{BIEN}" d="M-600 390C-400 360 -200 420 0 385C200 350 330 405 520 385S870 355 1200 395C1420 420 1600 360 1800 390V440H-600Z"/>'
        f'<path d="M-420 414q28 -14 56 0t56 0M1450 416q28 -14 56 0t56 0M20 412q28 -14 56 0t56 0M940 414q28 -14 56 0t56 0M420 424q24 -12 48 0t48 0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round"/>'
        f'<path fill="#FFE3B0" d="M440 440C500 396 664 378 650 352S560 324 608 296H618C596 322 702 332 692 362S604 412 580 440Z"/>'
        f'<g transform="translate(628 340)"><circle cx="-22" cy="24" r="13" fill="{NAVY}"/><circle cx="26" cy="24" r="13" fill="{NAVY}"/><circle cx="-22" cy="24" r="5" fill="#fff"/><circle cx="26" cy="24" r="5" fill="#fff"/>'
        f'<path d="M-36 18C-34 -2 -14 -4 -6 8H10L20 -16H28L38 18H12L8 24H-10C-12 14 -26 12 -36 18Z" fill="{SAN}"/>'
        f'<path d="M-12 2L-6 -24L8 -28L20 -10" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="2" cy="-42" r="12" fill="#F2B48C"/><path d="M-11 -44A13 13 0 0 1 15 -46Z" fill="{XOAI}"/><rect x="-27" y="-26" width="18" height="24" rx="6" fill="{BIEN}"/></g>'
        f'{b}{lap_lanh(420, 70, 14)}{lap_lanh(790, 62, 11, SAN)}{lap_lanh(260, 232, 9, "#fff")}{not_nhac(245, 180, "#6D4AE8", .8)}',
        ' preserveAspectRatio="xMidYMax slice"').replace('viewBox="0 0 2400 440"', 'viewBox="-600 0 2400 440"'))

def _play():
    song = ''.join(f'<rect x="{62+i*17}" y="{262-h}" width="9" height="{h}" rx="4.5" fill="#6D4AE8"/>' for i, h in enumerate([18, 34, 24, 46, 30, 16, 38, 52, 28, 40, 20, 32, 44, 22, 36, 16]))
    return (f'<circle cx="244" cy="126" r="92" fill="{NAVY}"/><circle cx="244" cy="126" r="70" fill="none" stroke="#3A4678" stroke-width="3"/><circle cx="244" cy="126" r="52" fill="none" stroke="#3A4678" stroke-width="3"/><circle cx="244" cy="126" r="30" fill="{SAN}"/><circle cx="244" cy="126" r="7" fill="#fff"/>'
            f'<rect x="62" y="54" width="148" height="148" rx="22" fill="#6D4AE8"/><circle cx="175" cy="88" r="16" fill="{XOAI}"/><path d="M62 170C96 122 120 134 142 160S186 132 210 150V180Q210 202 188 202H84Q62 202 62 180Z" fill="#A58CFF"/><path d="M118 92L160 118L118 144Z" fill="#fff" stroke="#fff" stroke-width="10" stroke-linejoin="round"/>'
            f'{song}{not_nhac(312, 36, "#6D4AE8", .9)}{not_nhac(26, 36, SAN, .65)}{lap_lanh(352, 230, 12)}')

def _cut():
    o = lambda x, c: f'<rect x="{x}" y="218" width="62" height="34" rx="6" fill="{c}"/>'
    lo = ''.join(f'<rect x="{66+i*22}" y="52" width="12" height="9" rx="2" fill="#fff"/><rect x="{66+i*22}" y="174" width="12" height="9" rx="2" fill="#fff"/>' for i in range(12))
    return (f'<rect x="54" y="44" width="292" height="148" rx="18" fill="{NAVY}"/>{lo}<rect x="66" y="68" width="268" height="100" rx="8" fill="#8FD6FF"/><circle cx="288" cy="96" r="18" fill="{XOAI}"/><path d="M66 168C112 108 148 118 186 150S262 104 334 138V160Q334 168 326 168H74Q66 168 66 160Z" fill="#3FB68B"/>'
            f'<rect x="132" y="138" width="136" height="20" rx="10" fill="#fff"/><path d="M146 148H214M224 148H254" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>'
            f'{o(40, SAN)}{o(106, XOAI)}{o(172, BIEN)}{o(238, "#6D4AE8")}{o(304, SAN)}<rect x="40" y="260" width="200" height="14" rx="7" fill="#C8431F"/><rect x="248" y="260" width="118" height="14" rx="7" fill="#7ED0A8"/><path d="M168 204V284" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/><circle cx="168" cy="204" r="8" fill="{NAVY}"/>'
            f'<g transform="translate(352 40) rotate(20)" fill="none" stroke="#C8431F" stroke-width="9" stroke-linecap="round"><circle cx="-12" cy="30" r="12"/><circle cx="16" cy="30" r="12"/><path d="M-6 19L18 -24M10 19L-14 -24"/></g>{lap_lanh(28, 58, 14)}')

def _stamp():
    return (f'<rect x="56" y="36" width="244" height="212" rx="14" fill="#fff" transform="rotate(-5 178 142)"/>'
            f'<g transform="rotate(-5 178 142)"><rect x="70" y="50" width="216" height="156" rx="6" fill="#8FD6FF"/><circle cx="238" cy="88" r="18" fill="{XOAI}"/><path d="M70 178C110 118 142 132 176 166S240 112 286 148V206H70Z" fill="#3FB68B"/><rect x="102" y="132" width="54" height="60" fill="#FFE3B0"/><path d="M94 134L129 102L164 134Z" fill="{SAN}"/><rect x="120" y="160" width="18" height="32" fill="#8A4B2A"/>'
            f'<rect x="164" y="162" width="114" height="38" rx="8" fill="#15204Acc"/><path d="M176 175H236M176 188H262" stroke="#fff" stroke-width="6" stroke-linecap="round"/><path d="M76 228H176" stroke="#0A6F6C" stroke-width="8" stroke-linecap="round"/></g>'
            f'<g transform="translate(316 96)"><path d="M0 92C-30 52 -44 30 -44 2A44 44 0 1 1 44 2C44 30 30 52 0 92Z" fill="{SAN}"/><circle cx="0" cy="2" r="17" fill="#fff"/></g>'
            f'<g transform="translate(262 196)"><rect width="104" height="72" rx="14" fill="#0A6F6C"/><rect x="24" y="-12" width="42" height="18" rx="6" fill="#0A6F6C"/><circle cx="52" cy="38" r="23" fill="#fff"/><circle cx="52" cy="38" r="13" fill="{NAVY}"/><circle cx="87" cy="16" r="6" fill="{XOAI}"/></g>{lap_lanh(36, 260, 14)}{lap_lanh(372, 48, 10)}')

def _clean():
    o = ''.join(f'<rect x="{146+(i%3)*38}" y="{86+(i//3)*42}" width="30" height="30" rx="8" fill="{c}"/>' for i, c in enumerate([BIEN, SAN, XOAI, '#6D4AE8', '#3FB68B', BIEN]))
    bot = ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#7ED0A8" stroke-width="3"/>' for x, y, r in [(92, 190, 18), (70, 156, 11), (108, 142, 7), (316, 108, 15), (338, 140, 8)])
    return (f'<rect x="128" y="34" width="144" height="236" rx="28" fill="{NAVY}"/><rect x="137" y="52" width="126" height="200" rx="14" fill="#EAFBF0"/>{o}'
            f'<rect x="150" y="190" width="100" height="14" rx="7" fill="#CFEBD8"/><rect x="150" y="190" width="72" height="14" rx="7" fill="#1A7A3D"/><circle cx="200" cy="229" r="14" fill="#1A7A3D"/><path d="M193 229L198 234L208 223" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<g transform="translate(312 178) rotate(24)"><rect x="-7" y="-84" width="14" height="92" rx="7" fill="#8A4B2A"/><path d="M-26 6H26L40 66H-40Z" fill="{XOAI}"/><path d="M-20 30V66M0 30V66M20 30V66" stroke="#D99A14" stroke-width="5"/><rect x="-28" y="0" width="56" height="14" rx="5" fill="{SAN}"/></g>'
            f'{bot}{lap_lanh(92, 76, 24)}{lap_lanh(322, 56, 18, "#1A7A3D")}{lap_lanh(60, 240, 12, BIEN)}')

# nền nhạt của từng ứng dụng: (trên, dưới)
NEN = {'play': ('#E4DBFF', '#F6F2FF'), 'cut': ('#FFDCCF', '#FFF3EE'), 'stamp': ('#C6EFE9', '#EFFBF9'), 'clean': ('#D2F1CC', '#F2FBF0')}
def canh(d):
    ve = {'play': _play, 'cut': _cut, 'stamp': _stamp, 'clean': _clean}[d]()
    return svg(400, 300, troi('n', *NEN[d]) + f'<rect width="400" height="300" fill="url(#n)"/><ellipse cx="200" cy="282" rx="170" ry="12" fill="#15204A14"/>{ve}')
