"""Quét GitHub, dựng vibe-code/du-lieu.json cho trang Tổng hợp vibe code.

Chạy: python3 nguon/vibe-code/quet.py   (đặt GITHUB_TOKEN để quét nhanh hơn)
Biến môi trường GIOI_HAN=5 để chạy thử ít dự án.
"""
import os, re, sys, json, time, math, datetime
from concurrent.futures import ThreadPoolExecutor
import requests

GOC = os.path.dirname(os.path.abspath(__file__))
RA = os.path.join(GOC, '..', '..', 'vibe-code', 'du-lieu.json')
TU = '2025-01-01'
GIOI_HAN = int(os.environ.get('GIOI_HAN', '0'))
API, RAW = 'https://api.github.com', 'https://raw.githubusercontent.com'

S = requests.Session()
S.headers['Accept'] = 'application/vnd.github+json'
if os.environ.get('GITHUB_TOKEN'): S.headers['Authorization'] = 'Bearer ' + os.environ['GITHUB_TOKEN']
if os.path.exists(os.path.expanduser('~/.ccr/ca-bundle.crt')): S.verify = os.path.expanduser('~/.ccr/ca-bundle.crt')

DICH = json.load(open(os.path.join(GOC, 'dich.json'), encoding='utf8'))
LOAI = set(json.load(open(os.path.join(GOC, 'loai-tru.json'), encoding='utf8')))
CAM = re.compile(r'hentai|porn|nsfw|\bxxx\b|\bsex|onlyfans|crack(ed)?\b|keygen|bypass|exploit|\bpoc\b|cve-\d|selfbot|trial reset|\bdpi\b|jailbreak|pirac|spyware|stalkerware|shadowrocket', re.I)

LINH_VUC = [
 ('bds', 'Bất động sản, đô thị', ['property management', 'building management']),
 ('field', 'Vận hành hiện trường', ['inspection checklist', 'field service']),
 ('crm', 'Chăm sóc khách hàng', ['crm', 'helpdesk ticket']),
 ('fin', 'Tài chính, ngân sách', ['expense tracker', 'invoice generator']),
 ('auto', 'Năng suất, tự động hóa', ['workflow automation', 'ocr']),
 ('dash', 'Bảng theo dõi, dữ liệu', ['analytics dashboard', 'google sheets']),
 ('edu', 'Giáo dục', ['flashcard', 'language learning']),
 ('hr', 'Nhân sự', ['attendance', 'hr management']),
 ('life', 'Tiện ích cá nhân, gia đình', ['habit tracker', 'parental control']),
 ('fun', 'Giải trí, trò chơi', ['browser game', 'game']),
 ('media', 'Video, đa phương tiện', ['video player', 'video editor']),
 ('audio', 'Âm thanh, nhạc', ['music player', 'audio editor']),
 ('img', 'Hình ảnh, đồ họa', ['image editor', 'background removal']),
]
VN_CHU_DE = [
 ('bds', r'real estate|property|bất động sản|building management|apartment|chung cư|tenant'),
 ('field', r'field service|inspection|checklist|technician'),
 ('crm', r'\bcrm\b|helpdesk|ticket|customer support|chatbot|zalo|messenger|telegram bot'),
 ('fin', r'expense|invoice|budget|finance|accounting|stock|trading|chứng khoán|payment|vietqr|bank'),
 ('hr', r'\bhr\b|attendance|payroll|recruit|employee|chấm công|tuyển dụng'),
 ('life', r'habit|parental|family|gia phả|weather|android tv|launcher|\bime\b|bộ gõ|vietnamese input'),
 ('edu', r'flashcard|education|\bstudy|course|quiz|tutor|ôn thi|ôn chứng chỉ|tài liệu môn|học lập trình|assignment|online judge|learning platform'),
 ('media', r'video|subtitle|youtube|movie|phim|reels|tiktok'),
 ('audio', r'audio|music|speech|\btts\b|voice|giọng|\basr\b|sound'),
 ('img', r'image|photo|\bdraw|design|ảnh|\b3d\b|blender|font|diagram'),
 ('fun', r'\bgame|godot|chess'),
 ('auto', r'automation|workflow|\bocr\b|n8n|scraper|crawler'),
 ('dash', r'dashboard|analytics|monitor|quota'),
]
DO_TIM = [('CLAUDE.md', 'Claude'), ('AGENTS.md', 'Agent (AGENTS.md)'), ('.cursorrules', 'Cursor'), ('.windsurfrules', 'Windsurf'),
 ('GEMINI.md', 'Gemini'), ('.clinerules', 'Cline'), ('.github/copilot-instructions.md', 'Copilot'), ('.bolt/prompt', 'Bolt'), ('.claude/settings.json', 'Claude')]
CHU_DE_AI = {'vibe-coding': 'Vibe', 'vibecoding': 'Vibe', 'claude-code': 'Claude', 'claude': 'Claude', 'cursor': 'Cursor', 'lovable': 'Lovable',
 'bolt-new': 'Bolt', 'v0': 'v0', 'ai-generated': 'AI', 'copilot': 'Copilot'}

def lay(url, **kw):
    for _ in range(5):
        try: r = S.get(url, timeout=30, **kw)
        except requests.RequestException: time.sleep(5); continue
        if r.status_code in (403, 429) and ('rate limit' in r.text.lower() or r.status_code == 429):
            cho = int(r.headers.get('Retry-After', 0)) or max(5, int(r.headers.get('X-RateLimit-Reset', time.time() + 30)) - int(time.time()) + 1)
            time.sleep(min(cho, 90)); continue
        return r
    return r

def tim(q, kieu='repositories', **them):
    r = lay(f'{API}/search/{kieu}', params={'q': q, 'per_page': 100 if kieu == 'users' else 30, **them,
            **({} if kieu == 'users' else {'sort': 'stars', 'order': 'desc'})})
    time.sleep(2.1)
    return r.json().get('items', []) if r.ok else []

def co(full, nhanh, duong):
    try: return S.head(f'{RAW}/{full}/{nhanh}/{duong}', timeout=20).status_code == 200
    except requests.RequestException: return False

def xem(it):
    full, nhanh = it['full_name'], it.get('default_branch') or 'main'
    cong_cu, dau = set(), []
    for duong, ten in DO_TIM:
        if co(full, nhanh, duong): cong_cu.add(ten); dau.append(duong)
    readme, env = co(full, nhanh, 'README.md'), co(full, nhanh, '.env')
    test = False
    try:
        r = S.get(f'{RAW}/{full}/{nhanh}/package.json', timeout=20)
        if r.status_code == 200:
            if 'lovable-tagger' in r.text or 'gpt-engineer' in r.text: cong_cu.add('Lovable'); dau.append('lovable-tagger')
            test = bool(re.search(r'"(vitest|jest|@playwright/test|cypress|mocha)"', r.text))
    except requests.RequestException: pass
    if not test and it.get('language') == 'Python': test = co(full, nhanh, 'tests/__init__.py') or co(full, nhanh, 'pytest.ini')
    ci = co(full, nhanh, '.github/workflows/ci.yml') or co(full, nhanh, '.github/workflows/test.yml')
    chu_de = [CHU_DE_AI[t] for t in it.get('topics', []) if t in CHU_DE_AI]
    mo_ta = (it.get('description') or '')
    nhac = bool(re.search(r'vibe[- ]?cod|built with (claude|cursor|lovable|bolt|v0)|made with (claude|cursor|lovable|bolt)|ai[- ]generated', mo_ta, re.I))
    for t in chu_de:
        if t in ('Claude', 'Cursor', 'Lovable', 'Bolt', 'v0', 'Copilot'): cong_cu.add(t)
    if chu_de or nhac: dau.append('mô tả/chủ đề nhắc AI')
    muc = 'cao' if any(d != 'mô tả/chủ đề nhắc AI' for d in dau) else ('tb' if dau else 'thap')
    ngay = (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(it['pushed_at'].replace('Z', '+00:00'))).days
    sao, lic, demo = it['stargazers_count'], bool(it.get('license')), bool((it.get('homepage') or '').strip())
    q = min(25, round(25 * math.log10(sao + 1) / 4)) + (20 if ngay <= 30 else 12 if ngay <= 90 else 5 if ngay <= 180 else 0)
    q += 15 * demo + 10 * lic + 10 * test + 10 * ci + 10 * readme
    rui = [x for x, c in [('Không có license', not lic), ('Đã lưu trữ (archived)', it.get('archived')), ('Không cập nhật > 6 tháng', ngay > 180),
                          ('Không có README', not readme), ('Không thấy test', not test)] if c]
    o = {'id': full, 'd': mo_ta[:220], 's': sao, 'f': it['forks_count'], 'l': it.get('language') or '', 'c': it['created_at'][:10],
         'p': it['pushed_at'][:10], 'h': (it.get('homepage') or '').strip()[:200], 'v': muc, 't': sorted(cong_cu), 'sg': dau, 'q': q,
         'r': rui, 'ts': test, 'ci': ci, 'tp': it.get('topics', [])[:6]}
    if full in DICH: o['dv'] = DICH[full]
    return o, env

def hop_le(it):
    return it['full_name'] not in LOAI and not CAM.search(it['full_name'] + ' ' + (it.get('description') or '') + ' ' + ' '.join(it.get('topics', [])))

def nghi_ngo(o):
    """Nhiều sao mà không ai sao chép: thường là kho mua sao, lấy tên phần mềm thương mại để mời tải tệp."""
    return o['s'] >= 80 and o['f'] == 0 and o['v'] != 'cao'

def chay(ds):
    with ThreadPoolExecutor(16) as ex: return [x for x in ex.map(xem, ds) if not nghi_ngo(x[0])]

def main():
    ra = {'date': datetime.date.today().isoformat(), 'since': TU, 'cats': [], 'env': 0}
    nguoi_vn = set()
    for loc in ['Vietnam', '"Viet Nam"', 'Hanoi', '"Ha Noi"', '"Ho Chi Minh"', 'HCMC', 'Saigon', '"Da Nang"']:
        for trang in range(1, 11):
            ds = tim(f'location:{loc} followers:>=15 repos:>=3', 'users', sort='followers', page=trang)
            nguoi_vn |= {u['login'] for u in ds}
            if len(ds) < 100 or GIOI_HAN: break
    print('Tác giả Việt Nam:', len(nguoi_vn), flush=True)
    env_ids = set()
    for k, ten, cum in LINH_VUC:
        gap = {}
        for c in cum:
            for them in ['', ' claude', ' cursor']:
                for it in tim(f'{c}{them} created:>{TU} stars:>=5 fork:false'):
                    if hop_le(it): gap.setdefault(it['full_name'], it)
        ds = sorted(gap.values(), key=lambda x: -x['stargazers_count'])[:GIOI_HAN or 60]
        kq = chay(ds)
        for o, env in kq:
            o['vnu'] = o['id'].split('/')[0] in nguoi_vn
            if env and o['v'] == 'cao': env_ids.add(o['id'])
        ra['cats'].append({'k': k, 'n': ten, 'kw': cum, 'repos': [o for o, _ in kq]})
        print(ten, len(gap), '→', len(kq), flush=True)
    ra['env'] = len(env_ids)
    gap, lo, duoi = {}, [], f' created:>{TU} stars:>=10 fork:false'
    for u in sorted(nguoi_vn):
        if lo and len(' '.join('user:' + x for x in lo + [u]) + duoi) > 250:
            for it in tim(' '.join('user:' + x for x in lo) + duoi): gap.setdefault(it['full_name'], it)
            lo = []
            if GIOI_HAN: break
        lo.append(u)
    if lo and not GIOI_HAN:
        for it in tim(' '.join('user:' + x for x in lo) + duoi): gap.setdefault(it['full_name'], it)
    for q in ['topic:vietnam', 'topic:vietnamese', 'topic:vietnamese-nlp', 'vietnamese in:name,description', 'vietnam in:name,description', '"tiếng việt"']:
        for it in tim(q + duoi): gap.setdefault(it['full_name'], it)
    ds = sorted((it for it in gap.values() if hop_le(it)), key=lambda x: -x['stargazers_count'])[:GIOI_HAN or 200]
    vn = []
    for o, _ in chay(ds):
        o['vnu'] = o['id'].split('/')[0] in nguoi_vn
        txt = (o['id'] + ' ' + o['d'] + ' ' + o.get('dv', '') + ' ' + ' '.join(o['tp'])).lower()
        o['cat'] = next((k for k, rx in VN_CHU_DE if re.search(rx, txt)), 'dev')
        vn.append(o)
    ra['vn'] = {'users': len(nguoi_vn), 'repos': vn}
    print('Dự án Việt Nam:', len(vn), flush=True)
    if sum(len(c['repos']) for c in ra['cats']) < (10 if GIOI_HAN else 300):
        sys.exit('Quét được quá ít dự án, giữ nguyên dữ liệu cũ.')
    os.makedirs(os.path.dirname(RA), exist_ok=True)
    json.dump(ra, open(RA, 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    thieu = sorted({o['id'] for c in ra['cats'] for o in c['repos'] if o['v'] != 'thap' and o['d'] and 'dv' not in o} | {o['id'] for o in vn if o['d'] and 'dv' not in o})
    print(f'Còn {len(thieu)} mô tả chưa dịch.')

main()
