# -*- coding: utf-8 -*-
"""Runtime sweep: load every built page in Chrome, collect console/page errors and failed requests."""
import io
import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
BASE = 'http://127.0.0.1:8791/'

pages = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    rel = os.path.relpath(dirpath, ROOT).replace(os.sep, '/')
    if rel.startswith(('_build', '_tmp', 'assets', '.git')):
        continue
    if 'index.html' in filenames:
        pages.append(rel + '/index.html' if rel != '.' else 'index.html')
pages.append('404.html')
pages = sorted(set(pages))

IGNORE = ('favicon',)

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=CH, headless=True)
    ctx = b.new_context(viewport={'width': 1366, 'height': 900})
    pg = ctx.new_page()
    cur = {'page': ''}
    errs = []

    def on_console(m):
        if m.type == 'error' and not any(x in m.text for x in IGNORE):
            errs.append('%s: console: %s' % (cur['page'], m.text[:200]))

    def on_pgerr(e):
        errs.append('%s: pageerror: %s' % (cur['page'], str(e)[:200]))

    def on_resp(r):
        if r.status >= 400 and '404.html' not in r.url:
            errs.append('%s: HTTP %d %s' % (cur['page'], r.status, r.url[:160]))

    def on_reqfail(r):
        errs.append('%s: reqfail %s' % (cur['page'], r.url[:160]))

    pg.on('console', on_console)
    pg.on('pageerror', on_pgerr)
    pg.on('response', on_resp)
    pg.on('requestfailed', on_reqfail)

    overflow = []
    for i, p in enumerate(pages):
        cur['page'] = p
        pg.goto(BASE + p, wait_until='load')
        pg.wait_for_timeout(120)
        sw = pg.evaluate('() => [document.documentElement.scrollWidth, window.innerWidth]')
        if sw[0] > sw[1] + 2:
            overflow.append('%s: desktop overflow %d > %d' % (p, sw[0], sw[1]))
    print('pages loaded:', len(pages))
    print('runtime errors:', len(errs))
    for x in errs[:40]:
        print('  E', x)
    print('desktop overflow:', len(overflow))
    for x in overflow[:30]:
        print('  O', x)

    # mobile overflow spot check on key templates
    mctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    mp = mctx.new_page()
    mob = []
    keys = ['index.html', 'products/index.html', 'products/suits/index.html', 'product/95259/index.html', 'basket/index.html',
            'basket/invoice/index.html', 'compare/index.html', 'about/index.html', 'contact/index.html', 'faq/index.html',
            'guid/index.html', 'blogs/index.html', 'blogs/test/index.html', 'gallery/index.html', 'profile/index.html',
            'loginRegister/index.html', 'AfterSalesService/index.html', 'BulkPurchase/index.html', 'brand/index.html',
            'sets/index.html', 'news/index.html', 'services/index.html', '404.html']
    for p in keys:
        mp.goto(BASE + p, wait_until='load')
        mp.wait_for_timeout(150)
        sw = mp.evaluate('() => [document.documentElement.scrollWidth, window.innerWidth, document.body.scrollWidth]')
        if sw[0] > sw[1] + 2 or sw[2] > sw[1] + 2:
            # find offending elements
            off = mp.evaluate('''() => {
              const w = window.innerWidth, out = [];
              document.querySelectorAll('body *').forEach(el => {
                const r = el.getBoundingClientRect();
                if (r.right > w + 2 || r.left < -2) {
                  const cs = getComputedStyle(el);
                  if (cs.position === 'fixed') return;
                  out.push(el.tagName + '.' + (el.className && el.className.baseVal !== undefined ? '' : String(el.className).slice(0,40)) + ' ' + Math.round(r.left) + '..' + Math.round(r.right));
                }
              });
              return out.slice(0, 6);
            }''')
            mob.append('%s: overflow %s %s' % (p, sw, off))
    print('mobile overflow:', len(mob))
    for x in mob[:30]:
        print('  M', x)
    b.close()
