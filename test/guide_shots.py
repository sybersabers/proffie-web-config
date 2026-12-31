#!/usr/bin/env python3
"""使い方ガイドの画面画像（guide/*.jpg）を、セーバーなしの見本データで撮り直す。使い方：python3 test/guide_shots.py   （Playwright が必要）"""
import glob, threading, functools, http.server
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=str(R)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
DATA = r"""() => {
  Object.defineProperty(Proffie, 'connected', {value: true, configurable: true});
  const c = (r, g, b) => [r, g, b].map(x => x * 257).join(','), C = d => ({type: 'COLOR', def: d}), W = c(255, 255, 255);
  const desc = [null, C(c(0, 0, 255))]; desc[9] = C(c(255, 97, 0)); desc[10] = C(W); desc[11] = C(c(255, 255, 0)); desc[13] = C(W); desc[15] = C(W); desc[16] = C(c(255, 97, 0));
  const P = [['Blue Knight', 'BlueKnight', [0, 0, 255]], ['Crimson', 'Crimson', [255, 0, 0]], ['Green Guard', 'GreenGuard', [0, 255, 0]], ['Purple Duel', 'PurpleDuel', [115, 0, 255]], ['White Wing', 'WhiteWing', [255, 255, 255]], ['Amber', 'Amber', [255, 97, 0]], ['Ocean', 'Ocean', [0, 135, 255]], ['Sunlight', 'Sunlight', [255, 255, 0]]];
  App.descCache = {'0 1': desc};
  App.data = {board: {config: 'config/MySaber.h', version: 'v8.10', prop: 'SaberFett263Buttons', buttons: 2, installed: 'Nov 14 2026 05:46:34'}, battery: 3.95,
    settings: {preset: 0, volume: 1200, clash: 3, dimming: 16384, variation: 0},
    presets: P.map(([name, f, k]) => ({name, font: f + ';common', track: 'tracks/theme.wav', styles: ['builtin 0 1 ' + c(...k)], variation: 0})),
    fonts: P.map(p => p[1]), tracks: ['tracks/theme.wav', 'tracks/duel.wav'], blades: [{blade: 1, max: 132, length: 132}], on: 1,
    gestures: {gestureon: 1, swingon: 1, twiston: 0, twistoff: 1, thruston: 0, stabon: 0, forcepush: 1, powerlock: 0, swingonspeed: 250, forcepushlen: 5, maxclash: 16, lockupdelay: 200, clashdetect: 0}};
  Batt.push && Batt.push(3.95);
  const ja = lang === 'ja', memo = ja ? '買ったときの状態' : 'As delivered', m2 = ja ? '色を変える前' : 'Before new colors';
  store.set('backups', [{at: '2026/12/20 21:14:08', config: 'config/MySaber.h', count: 8}, {at: '2026/12/18 20:02:51', config: 'config/MySaber.h', count: 8, manual: true, memo: m2}, {at: '2026/11/14 10:30:22', config: 'config/MySaber.h', count: 8, manual: true, memo}]);
  store.set('sdHist', [{at: '2026/12/18 20:10', config: 'MySaber.h', s: 16.8, memo: ja ? '前の SD カード' : 'Old SD card'}]);
  App.live = true; App.sel = 1; App.linkBlades = true; App.loadForm(); App.tab = 'presets';
  App.q = async () => ({text: Array(64).fill('Z9Z').join('\n') + '\nAverage speed: 2901 kb/s, 32.9 simultaneous streams\nTime to open files:\n Average time: 4200 us'});
  App.renderHeader(); App.render(); Preview.setState && Preview.setState(true);
}"""
exe = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or [None])[0]
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=exe)
    for l in ('ja', 'en'):
        ctx = b.new_context(locale='ja-JP' if l == 'ja' else 'en-US', viewport={'width': 1200, 'height': 900}, device_scale_factor=1.5)
        pg = ctx.new_page(); er = []; pg.on('pageerror', lambda e: er.append(str(e)[:300]))
        pg.goto(f'http://127.0.0.1:{srv.server_port}/index.html'); pg.wait_for_timeout(500)
        pg.evaluate(DATA); pg.add_style_tag(content='header,.board{display:none!important}.savebar{position:static!important}main{padding-top:6px!important}')
        def shot(name, h=None):
            pg.wait_for_timeout(700); pg.mouse.move(0, 0)
            t = pg.locator('nav.tabs').bounding_box(); e = pg.locator('.tabbody').bounding_box(); sy = pg.evaluate('scrollY')
            y = t['y'] + sy - 6; bot = e['y'] + sy + e['height'] + 8
            pg.screenshot(path=str(R / 'guide' / f'{name}-{l}.jpg'), type='jpeg', quality=84, full_page=True, clip={'x': 8, 'y': y, 'width': 1184, 'height': min(h or 9999, bot - y)})
        shot('presets')
        for k, h in (('settings', None), ('controls', 760), ('backup', None)):
            pg.evaluate("k => { App.tab = k; App.render(); }", k); shot(k, h)
        pg.evaluate("() => { App.tab = 'sd'; App.data.on = 0; App.render(); }"); pg.click('#btnSdTest'); pg.wait_for_function('!App.sdRunning'); pg.wait_for_timeout(3500); shot('sd')
        print(l, er); ctx.close()
    b.close()
