# -*- coding: utf-8 -*-
"""Capture review screenshots of key pages (desktop + mobile)."""
import os
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
BASE = 'http://127.0.0.1:8791/'
OUT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '_tmp', 'shots'))
os.makedirs(OUT, exist_ok=True)

shots = [
    ('home_desktop_top.png', 'index.html', 1366, 900, 0),
    ('home_desktop_mid.png', 'index.html', 1366, 900, 950),
    ('home_desktop_cats.png', 'index.html', 1366, 900, 2100),
    ('products_desktop.png', 'products/index.html', 1366, 900, 250),
    ('product_desktop.png', 'product/suits/index.html', 1366, 900, 120),
    ('blogs_desktop.png', 'blogs/index.html', 1366, 900, 300),
    ('post_desktop.png', 'blogs/test/index.html', 1366, 900, 200),
    ('gallery_desktop.png', 'gallery/index.html', 1366, 900, 280),
    ('contact_desktop.png', 'contact/index.html', 1366, 900, 280),
    ('faq_desktop.png', 'faq/index.html', 1366, 900, 280),
    ('sets_desktop.png', 'sets/index.html', 1366, 900, 280),
    ('about_desktop.png', 'about/index.html', 1366, 900, 280),
    ('invoice_desktop.png', 'basket/invoice/index.html', 1366, 900, 200),
    ('profile_desktop.png', 'profile/index.html', 1366, 900, 150),
    ('brand_desktop.png', 'brand/index.html', 1366, 900, 0),
    ('auth_desktop.png', 'loginRegister/index.html', 1366, 900, 200),
]

with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=CH, headless=True)
    ctx = b.new_context(viewport={'width': 1366, 'height': 900})
    pg = ctx.new_page()
    pg.goto(BASE + 'index.html', wait_until='load')
    # seed storage: two cart items, one wishlist, one compare
    pg.evaluate("""() => {
      const P = window.NAMAD.products;
      const a = P.find(p => p.inStock && p.price > 0 && p.cat === 'suits');
      const b = P.find(p => p.inStock && p.price > 0 && p.id !== a.id);
      const sz = (p) => (p.sizes || []).find(s => (p.sold || []).indexOf(s) === -1) || p.sizes[0];
      localStorage.setItem('namad_cart', JSON.stringify([{id:String(a.id), size: sz(a), color: a.colors[0][0], qty:1},{id:String(b.id), size: sz(b), color: b.colors[0][0], qty:1}]));
      localStorage.setItem('namad_wishlist', JSON.stringify([String(a.id)]));
      localStorage.setItem('namad_compare', JSON.stringify([String(a.id), String(b.id)]));
    }""")
    for name, path, w, h, y in shots:
        pg.set_viewport_size({'width': w, 'height': h})
        pg.goto(BASE + path, wait_until='load')
        pg.wait_for_timeout(900)
        if y:
            pg.evaluate('(y) => window.scrollTo(0, y)', y)
            pg.wait_for_timeout(700)
            # trigger lazy images in view
            pg.evaluate('() => window.scrollBy(0, 1)')
            pg.wait_for_timeout(500)
        pg.screenshot(path=os.path.join(OUT, name))
        print('shot', name)
    ctx.close()

    # mobile
    mctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    mp = mctx.new_page()
    for name, path, y in [
        ('home_mobile_top.png', 'index.html', 0),
        ('home_mobile_cards.png', 'index.html', 780),
        ('products_mobile.png', 'products/index.html', 200),
        ('product_mobile.png', 'product/suits/index.html', 260),
        ('invoice_mobile.png', 'basket/invoice/index.html', 100),
        ('blogs_mobile.png', 'blogs/index.html', 200),
        ('sets_mobile.png', 'sets/index.html', 300),
    ]:
        mp.goto(BASE + path, wait_until='load')
        mp.wait_for_timeout(900)
        mp.evaluate("""() => {
          try {
            const P = window.NAMAD.products;
            const a = P.find(p => p.inStock && p.price > 0 && p.cat === 'suits');
            const sz = (p) => (p.sizes || []).find(s => (p.sold || []).indexOf(s) === -1) || p.sizes[0];
            if (!localStorage.getItem('namad_cart')) localStorage.setItem('namad_cart', JSON.stringify([{id:String(a.id), size: sz(a), color: a.colors[0][0], qty:1}]));
          } catch (e) {}
        }""")
        if path.startswith('basket'):
            mp.reload(wait_until='load')
            mp.wait_for_timeout(700)
        if y:
            mp.evaluate('(y) => window.scrollTo(0, y)', y)
            mp.wait_for_timeout(700)
        mp.screenshot(path=os.path.join(OUT, name))
        print('shot', name)
    # mobile menu open
    mp.goto(BASE + 'index.html', wait_until='load')
    mp.wait_for_timeout(600)
    mp.click('[data-open-menu] >> nth=0')
    mp.wait_for_timeout(700)
    mp.screenshot(path=os.path.join(OUT, 'mobile_menu.png'))
    mp.keyboard.press('Escape')
    mp.wait_for_timeout(600)
    mp.click('header [data-open-cart]')
    mp.wait_for_timeout(700)
    mp.screenshot(path=os.path.join(OUT, 'mobile_cart_drawer.png'))
    print('shot mobile_menu / drawer')
    mctx.close()
    b.close()
