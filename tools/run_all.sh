#!/bin/sh
# Tái lập toàn bộ: kiểm răng của cổng, tính dự báo, dựng trang. Dùng "freeze" làm đối số để đóng băng.
set -e
cd "$(dirname "$0")/.."
python3 tools/test_gates.py
python3 tools/engine.py ${1:-predict}
python3 - <<'PY'
import json, os, glob, re
t = open('engine/template.html').read().replace('{{CSS}}', open('engine/_css.txt').read())
open('engine/index.html', 'w').write(t)
os.makedirs('site/data', exist_ok=True)
open('site/index.html', 'w').write(t)
import shutil; shutil.copy('build/bundle.json', 'site/data/bundle.json')
fz = sorted(glob.glob('freeze/predictions_*.json'))
if fz:
    line = open('freeze/FROZEN.txt').read().strip().splitlines()[-1].split()
    json.dump({'frozen_at': line[0], 'file': line[1], 'sha256': line[2].split('=')[1], 'bundle': line[3].split('=')[1]}, open('site/data/freeze.json', 'w'))
else:
    json.dump({'frozen_at': 'chưa đóng băng', 'sha256': '', 'bundle': ''}, open('site/data/freeze.json', 'w'))
PY
echo "Xong. Trang ở site/."
