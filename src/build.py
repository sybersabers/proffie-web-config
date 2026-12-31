#!/usr/bin/env python3
"""src/ の部品を組み立てて、公開用の index.html を作る。
  index.html      … 通常（USB 接続）
  ble/index.html  … Bluetooth 接続用（https://webconfig.sybersabers.com/ble）。/BLE などは 404.html が /ble/ へ転送
  guide/index.html … 使い方ガイド（src/guide.html）。画面画像は test/guide_shots.py で撮り直す
  about/index.html … 紹介ページ（src/about-content.html を包んだもの。同じ中身を Shopify のページにも貼る）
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

# 紹介ページ：Shopify 用の本文（about-content.html）をそのまま使い、サイト用のヘッダーとフッターを付ける
body = (src / 'about-content.html').read_text(encoding='utf-8')
body = body.replace('https://webconfig.sybersabers.com/about/', '').replace('href="https://webconfig.sybersabers.com/" target="_blank" rel="noopener"', 'href="/"')
page = f"""<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Proffie Web Config について（特徴・使い方）</title>
<meta name="description" content="Proffieboard のセーバー設定をブラウザで変更できる無料ツール Proffie Web Config の特徴と使い方。">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/apple-touch-icon.png"><meta name="theme-color" content="#03060b">
<style>
body{{margin:0;background:#03060b}}
.ab-bar{{position:sticky;top:0;z-index:5;display:flex;align-items:center;gap:12px;padding:12px 22px;background:rgba(3,6,11,.92);border-bottom:1px solid rgba(55,226,255,.18);backdrop-filter:blur(6px)}}
.ab-bar a.logo{{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font:700 15px/1 Arial,sans-serif;letter-spacing:.12em}}
.ab-bar a.gd{{margin-left:auto;color:#9fecff;font:14px/1 Arial,sans-serif}}
.ab-bar a.go{{color:#02121a;background:#37e2ff;text-decoration:none;font:700 13px/1 Arial,sans-serif;letter-spacing:.1em;padding:10px 18px}}
.ab-foot{{max-width:1100px;margin:0 auto;padding:22px;color:#6f93a8;font:12px/1.7 Arial,sans-serif;text-align:center}}
.ab-foot a{{color:#9fc3d6}}
.pwc-about{{border-radius:0}}
</style></head><body>
<div class="ab-bar"><a class="logo" href="/"><img src="/favicon.svg" width="26" height="26" alt="">PROFFIE WEB CONFIG</a><a class="gd" href="/guide/">使い方</a><a class="go" href="/">ツールを開く</a></div>
{body}
<div class="ab-foot">Made by <a href="https://sybersabers.com/?utm_source=webconfig&amp;utm_medium=referral&amp;utm_campaign=proffie_web_config" target="_blank" rel="noopener">SYBER SABERS</a> · © 2026 SYBER SABERS. All rights reserved.</div>
</body></html>
"""
(root / 'about').mkdir(exist_ok=True)
(root / 'about' / 'index.html').write_text(page, encoding='utf-8')
print('built', root / 'about' / 'index.html')

# 使い方ガイド（src/guide.html にフォントを埋め込む）
g = (src / 'guide.html').read_text(encoding='utf-8').replace('/*__FONTS__*/', (src / 'fonts.css').read_text(encoding='utf-8'))
(root / 'guide').mkdir(exist_ok=True)
(root / 'guide' / 'index.html').write_text(g, encoding='utf-8')
print('built', root / 'guide' / 'index.html')
