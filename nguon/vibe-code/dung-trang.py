"""Dựng vibe-code/index.html từ khung.html: chèn phông của Phố Ứng Dụng và mã phiên bản dữ liệu."""
import os, re, hashlib
G = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(G, '..', '..')
css = open(os.path.join(R, 'ung-dung', 'trang.css'), encoding='utf8').read()
font = '\n'.join(re.findall(r'@font-face\{[^}]*\}', css)).replace('url(font/', 'url(/ung-dung/font/')
du_lieu = open(os.path.join(R, 'vibe-code', 'du-lieu.json'), 'rb').read()
t = open(os.path.join(G, 'khung.html'), encoding='utf8').read().replace('/*FONT*/', font).replace('%%PHIEN%%', hashlib.sha256(du_lieu).hexdigest()[:8])
open(os.path.join(R, 'vibe-code', 'index.html'), 'w', encoding='utf8').write(t)
print('Đã dựng vibe-code/index.html')
