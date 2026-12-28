#!/usr/bin/env python3
"""Dựng web Vivuzo (tệp tĩnh ở vivuzo/, trang do tao.py tạo) sang kho vivuzo/vivuzo.github.io để chạy ở vivuzo.com.
Cách dùng: python3 nguon/vivuzo/xuat.py <thư mục kho đích>"""
import os, re, shutil, sys

GOC = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
dich = os.path.abspath(sys.argv[1])
for ten in os.listdir(dich):
    if ten in ('.git', '.github', 'CNAME', 'README.md'): continue
    p = os.path.join(dich, ten)
    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
shutil.copytree(os.path.join(GOC, 'vivuzo'), dich, dirs_exist_ok=True, ignore=shutil.ignore_patterns('*.html'))
# vivuzo/ chỉ chứa trang chuyển hướng: dựng trang thật đè lên
sys.path.insert(0, os.path.join(GOC, 'nguon', 'vivuzo'))
import tao
os.chdir(GOC)
tao.main(dich, chuyen=False)
for thu_muc, _, tep in os.walk(dich):
    for t in tep:
        if not t.endswith('.html'): continue
        p = os.path.join(thu_muc, t); s = open(p, encoding='utf-8').read()
        ve_goc = os.path.relpath(dich, thu_muc).replace(os.sep, '/') + '/'
        def anh(m):
            moi = os.path.join(dich, 'anh', 'man', m[1]); os.makedirs(os.path.dirname(moi), exist_ok=True)
            shutil.copy(os.path.join(GOC, 'ung-dung', 'anh', m[1]), moi)
            return f'src="{ve_goc}anh/man/{m[1]}"'
        s = re.sub(r'src="(?:\.\./|\./)+ung-dung/anh/([^"]+)"', anh, s)
        s = re.sub(r'href="(?:\.\./|\./)+ung-dung/', 'href="https://dangngocson.com/ung-dung/', s)
        open(p, 'w', encoding='utf-8').write(s)
open(os.path.join(dich, '.nojekyll'), 'w').close()
