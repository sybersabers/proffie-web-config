#!/usr/bin/env python3
"""src/ の部品を組み立てて、公開用の index.html を作る。
  index.html      … 通常（USB 接続）
  ble/index.html  … Bluetooth 接続用（https://webconfig.sybersabers.com/ble）。/BLE などは 404.html が /ble/ へ転送
使い方：python3 src/build.py   （リポジトリのどこから実行してもよい）"""
from pathlib import Path
src = Path(__file__).resolve().parent
root = src.parent
parts = ['i18n.js', 'core.js', 'preview.js', 'controls.js', 'app.js']
js = "'use strict';\n" + "\n".join((src / f).read_text(encoding='utf-8') for f in parts)
html = (src / 'shell.html').read_text(encoding='utf-8')
html = html.replace('/*__FONTS__*/', (src / 'fonts.css').read_text(encoding='utf-8')).replace('/*__SCRIPTS__*/', js)
(root / 'index.html').write_text(html, encoding='utf-8')
print('built', root / 'index.html', len(html), 'bytes')
flag = 'const BLE_MODE = false;'
assert html.count(flag) == 1
ble = html.replace(flag, 'const BLE_MODE = true;')
(root / 'ble').mkdir(exist_ok=True)
(root / 'ble' / 'index.html').write_text(ble, encoding='utf-8')
print('built', root / 'ble' / 'index.html')
