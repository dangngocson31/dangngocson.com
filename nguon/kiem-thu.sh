#!/bin/bash
# Kiểm thử nhanh trên Linux, không tốn phút GitHub. Thoát mã 0 là đạt. Cần: pip install segno==1.6.6 playwright.
set -uo pipefail; cd "$(dirname "$0")/.."
HONG=0; N=$(mktemp -d)
bai() { local t=$1; shift; if "$@" >"$N/$t" 2>&1; then echo "ĐẠT   $t"; else echo "HỎNG  $t"; tail -20 "$N/$t"; HONG=1; fi; }
can() { for c in "$@"; do command -v "$c" >/dev/null || { echo "Máy này thiếu $c"; exit 1; }; done; }
can python3 google-chrome
bai dung-tu-sach python3 nguon/tu-sach/dung.py
bai dung-trang-chu python3 nguon/trang-chu/dung.py
bai dung-trang python3 nguon/tao-trang.py --tai-cho
bai mo-trang python3 nguon/thu_trang.py
exit $HONG
