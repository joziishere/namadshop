# -*- coding: utf-8 -*-
"""Functional end-to-end flows in headless Chrome against the local static server."""
import json
import re
import sys
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding='utf-8')
CH = r'C:\Program Files\Google\Chrome\Application\chrome.exe'
BASE = 'http://127.0.0.1:8791/'
results = []


def check(name, cond, info=''):
    results.append((bool(cond), name, info))
    if not cond:
        print('  FAIL', name, ('| ' + str(info)[:240]) if info else '')


FA_DIGITS = dict(zip('۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩', '01234567890123456789'))


def num(text):
    if text is None:
        return None
    s = ''.join(FA_DIGITS.get(ch, ch) for ch in str(text))
    m = re.findall(r'-?\d[\d,٬]*', s.replace(' ', ''))
    vals = []
    for x in m:
        x = x.replace(',', '').replace('٬', '')
        try:
            vals.append(int(x))
        except ValueError:
            pass
    return vals


def first_num(text):
    v = num(text)
    return v[-1] if v else None


def storage(page, key):
    return page.evaluate("(k) => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } }", key)


def wait(page, ms=350):
    page.wait_for_timeout(ms)


with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path=CH, headless=True)
    ctx = b.new_context(viewport={'width': 1366, 'height': 900})
    pg = ctx.new_page()
    errs = []
    pg.on('console', lambda m: errs.append(m.text[:180]) if m.type == 'error' else None)
    pg.on('pageerror', lambda e: errs.append('PAGEERR ' + str(e)[:180]))

    # ---------------- home ----------------
    pg.goto(BASE + 'index.html', wait_until='load')
    wait(pg, 300)
    # skip link + keyboard
    pg.keyboard.press('Tab')
    cls = pg.evaluate("() => document.activeElement && document.activeElement.className")
    check('skip link focused on first Tab', 'skip-link' in (cls or ''), cls)
    # hero slider
    act0 = pg.evaluate("() => [...document.querySelectorAll('.hero-slide')].findIndex(e => e.classList.contains('is-active'))")
    cur0 = pg.inner_text('[data-hero-current]')
    pg.click('[data-hero-next]')
    wait(pg, 900)
    act1 = pg.evaluate("() => [...document.querySelectorAll('.hero-slide')].findIndex(e => e.classList.contains('is-active'))")
    cur1 = pg.inner_text('[data-hero-current]')
    check('hero next changes slide', act0 != act1 and cur0 != cur1, (act0, act1, cur0, cur1))
    # countdown runs
    cdt = pg.inner_text('[data-countdown]')
    check('countdown has Persian digits', any(ch in cdt for ch in '۰۱۲۳۴۵۶۷۸۹'), cdt[:80])
    # home cards
    ncards = pg.locator('.product-card').count()
    check('home shows product cards', ncards >= 8, ncards)

    # ---------------- search ----------------
    pg.click('[data-open-search] >> nth=0')
    wait(pg, 250)
    pg.fill('#searchInput', 'کت')
    wait(pg, 450)
    nres = pg.locator('#searchResults [data-search-result]').count()
    check('search shows results for کت', nres > 0, nres)
    pg.keyboard.press('Escape')
    wait(pg, 550)
    check('Escape closes search overlay', pg.evaluate("() => document.querySelector('#searchOverlay').hidden === true"))

    # ---------------- quick view ----------------
    pg.click('.product-card [data-quick-view] >> nth=0')
    wait(pg, 400)
    qv_open = pg.evaluate("() => { const q = document.querySelector('#quickView'); return !q.hidden && q.classList.contains('is-open'); }")
    check('quick view opens', qv_open)
    check('quick view has title', len(pg.inner_text('#quickViewTitle').strip()) > 2, pg.inner_text('#quickViewTitle'))
    qv_id = pg.get_attribute('#quickView', 'data-id')
    pg.click('#quickView [data-qv-inc]')
    check('quick view qty increments', pg.inner_text('#quickView [data-qv-qty]') == '۲', pg.inner_text('#quickView [data-qv-qty]'))
    pg.click('#quickView [data-qv-add]')
    wait(pg, 250)
    check('quick view add fills cart', pg.inner_text('[data-cart-count] >> nth=0') == '۲', pg.inner_text('[data-cart-count] >> nth=0'))
    pg.keyboard.press('Escape')
    wait(pg, 550)
    check('Escape closes quick view', pg.evaluate("() => document.querySelector('#quickView').hidden === true"))

    # ---------------- add to cart from card + drawer ----------------
    before = first_num(pg.inner_text('[data-cart-count] >> nth=0'))
    pg.click('.product-card:not([data-id="%s"]) .card-add:not([disabled]) >> nth=0' % qv_id)
    wait(pg, 300)
    after = first_num(pg.inner_text('[data-cart-count] >> nth=0'))
    check('card add increments cart count', after == before + 1, (before, after))
    pg.click('header [data-open-cart]')
    wait(pg, 450)
    check('cart drawer opens', pg.evaluate("() => document.querySelector('#cartDrawer').classList.contains('is-open')"))
    nlines = pg.locator('#cartDrawerBody .cart-line').count()
    check('cart drawer lists lines', nlines >= 2, nlines)
    qty_before = sum(x['qty'] for x in storage(pg, 'namad_cart'))
    pg.click('#cartDrawerBody [data-cart-inc] >> nth=0')
    wait(pg, 200)
    qty_after = sum(x['qty'] for x in storage(pg, 'namad_cart'))
    check('drawer inc updates storage', qty_after == qty_before + 1, (qty_before, qty_after))
    sub_txt = pg.inner_text('#cartDrawerSubtotal')
    check('drawer subtotal is toman', 'تومان' in sub_txt, sub_txt)
    pg.click('#cartDrawerBody [data-cart-inc] >> nth=0')  # bump again so free-ship bar moves
    wait(pg, 150)
    pg.click('#cartDrawerBody [data-cart-remove] >> nth=0')
    wait(pg, 300)
    nlines2 = pg.locator('#cartDrawerBody .cart-line').count()
    check('drawer remove drops a line', nlines2 == nlines - 1, (nlines, nlines2))
    pg.keyboard.press('Escape')
    wait(pg, 550)

    # ---------------- wishlist ----------------
    pg.click('.product-card .wish-btn >> nth=0')
    wait(pg, 250)
    check('wishlist count badge appears', pg.inner_text('[data-wishlist-count] >> nth=0') == '۱', pg.inner_text('[data-wishlist-count] >> nth=0'))
    wstorage = storage(pg, 'namad_wishlist')
    check('wishlist saved to localStorage', isinstance(wstorage, list) and len(wstorage) == 1, wstorage)
    pg.click('header [data-open-wishlist]')
    wait(pg, 450)
    check('wishlist drawer lists item', pg.locator('#wishlistDrawerBody .cart-line').count() == 1)
    pg.keyboard.press('Escape')
    wait(pg, 550)

    # ---------------- profile liked ----------------
    pg.goto(BASE + 'profile/liked/index.html', wait_until='load')
    wait(pg, 300)
    check('liked page renders wishlist card', pg.locator('[data-wishlist-grid] .product-card').count() == 1)
    check('liked page hides empty state', pg.evaluate("() => document.querySelector('[data-wishlist-empty]').hidden === true"))

    # ---------------- product page ----------------
    prod = pg.evaluate("""() => {
      const ps = window.NAMAD.products.filter(p => p.inStock && p.price > 0 && (p.sizes||[]).some(s => (p.sold||[]).indexOf(s) === -1));
      ps.sort((a,b) => (b.colors||[]).length - (a.colors||[]).length);
      return ps[0];
    }""")
    purl = BASE + 'product/' + prod['slug'].replace(' ', '%20') + '/index.html'
    pg.goto(purl, wait_until='load')
    wait(pg, 300)
    check('product page matches data', pg.get_attribute('[data-product]', 'data-product') == str(prod['id']), prod['id'])
    src0 = pg.get_attribute('#galleryMainImg', 'src')
    pg.click('[data-gallery-thumb] >> nth=1')
    wait(pg, 200)
    src1 = pg.get_attribute('#galleryMainImg', 'src')
    check('gallery thumb swaps main image', src0 != src1, (src0, src1))
    thumb_pressed = pg.get_attribute('[data-gallery-thumb] >> nth=1', 'aria-pressed')
    check('thumb gets aria-pressed', thumb_pressed == 'true', thumb_pressed)
    pg.click('#zoomBtn')
    wait(pg, 200)
    check('zoom toggles class', pg.evaluate("() => document.querySelector('#galleryMain').classList.contains('is-zoomed')"))
    pg.click('#zoomBtn')
    wait(pg, 150)
    check('zoom toggles off', not pg.evaluate("() => document.querySelector('#galleryMain').classList.contains('is-zoomed')"))
    # variant selection
    sizes = pg.locator('[data-size]:not([disabled])')
    check('has enabled sizes', sizes.count() >= 1, sizes.count())
    last_sz = sizes.nth(sizes.count() - 1)
    sz_val = last_sz.get_attribute('data-size')
    last_sz.click()
    wait(pg, 150)
    check('selected size label updates', sz_val in pg.inner_text('[data-selected-size]'), (sz_val, pg.inner_text('[data-selected-size]')))
    if pg.locator('[data-color]').count() > 1:
        cval = pg.get_attribute('[data-color] >> nth=1', 'data-color')
        pg.click('[data-color] >> nth=1')
        wait(pg, 150)
        check('selected color label updates', cval in pg.inner_text('[data-selected-color]'), (cval, pg.inner_text('[data-selected-color]')))
    pg.click('[data-product-inc]')
    check('product qty increments', pg.inner_text('[data-product-qty] output') == '۲', pg.inner_text('[data-product-qty] output'))
    cnt0 = first_num(pg.inner_text('[data-cart-count] >> nth=0'))
    pg.click('[data-product-add]')
    wait(pg, 300)
    cnt1 = first_num(pg.inner_text('[data-cart-count] >> nth=0'))
    check('product add adds qty 2', cnt1 == cnt0 + 2, (cnt0, cnt1))
    cart_now = storage(pg, 'namad_cart')
    found = [x for x in cart_now if x['id'] == str(prod['id']) and x['size'] == sz_val]
    check('cart line keeps chosen size', bool(found) and found[0]['qty'] >= 2, found)
    # wishlist + compare on product page
    pg.click('.product-info [data-wishlist], [data-product] [data-wishlist] >> nth=0')
    wait(pg, 250)
    check('product wishlist count 2', pg.inner_text('[data-wishlist-count] >> nth=0') == '۲', pg.inner_text('[data-wishlist-count] >> nth=0'))
    pg.click('[data-compare] >> nth=0')
    wait(pg, 250)
    check('compare count 1', pg.inner_text('[data-compare-count] >> nth=0') == '۱', pg.inner_text('[data-compare-count] >> nth=0'))
    cmp_store = storage(pg, 'namad_compare')
    check('compare saved', isinstance(cmp_store, list) and str(prod['id']) in cmp_store, cmp_store)

    # ---------------- compare page ----------------
    pg.goto(BASE + 'compare/index.html', wait_until='load')
    wait(pg, 300)
    check('compare table renders', pg.locator('#compareArea table.compare-table').count() == 1)
    cnt2 = first_num(pg.inner_text('[data-cart-count] >> nth=0'))
    pg.click('#compareArea [data-add-to-cart] >> nth=0')
    wait(pg, 300)
    cnt3 = first_num(pg.inner_text('[data-cart-count] >> nth=0'))
    check('compare add to cart works', cnt3 == cnt2 + 1, (cnt2, cnt3))
    pg.click('[data-compare-clear]')
    wait(pg, 300)
    check('compare clear shows empty', pg.locator('#compareArea .compare-empty').count() == 1)

    # ---------------- basket page ----------------
    pg.goto(BASE + 'basket/index.html', wait_until='load')
    wait(pg, 300)
    cart_data = storage(pg, 'namad_cart')
    check('basket rows equal cart lines', pg.locator('#cartPageContent .cart-row').count() == len(cart_data), (pg.locator('#cartPageContent .cart-row').count(), len(cart_data)))
    q0 = sum(x['qty'] for x in cart_data)
    pg.click('#cartPageContent [data-cart-inc] >> nth=0')
    wait(pg, 250)
    q1 = sum(x['qty'] for x in storage(pg, 'namad_cart'))
    check('basket inc updates qty', q1 == q0 + 1, (q0, q1))
    check('basket summary total present', 'مبلغ قابل پرداخت' in pg.inner_text('.cart-summary'))

    # ---------------- invoice / checkout ----------------
    pg.goto(BASE + 'basket/invoice/index.html', wait_until='load')
    wait(pg, 350)
    check('checkout area visible', pg.evaluate("() => document.querySelector('#checkoutArea').hidden === false"))
    n_items = pg.locator('#checkoutItems .checkout-item').count()
    check('checkout items listed', n_items == len(storage(pg, 'namad_cart')), n_items)
    pg.fill('#ckName', 'آرمان رضایی')
    pg.fill('#ckPhone', '09125551122')
    pg.fill('#ckCity', 'تهران')
    pg.fill('#ckPostal', '1584736512')
    pg.fill('#ckAddress', 'خیابان سهروردی، کوچه فرهاد، پلاک ۴، واحد ۲')
    pg.check('input[name="shipping"][value="courier"]', force=True)
    wait(pg, 200)

    def summary():
        rows = pg.locator('#checkoutSummaryLines .summary-line').all_inner_texts()
        return rows

    rows = summary()
    check('summary shows courier shipping 750000', any('۷۵۰٬۰۰۰' in r or '750' in r for r in rows) or any('رایگان' in r for r in rows), rows)

    # invalid coupon
    pg.fill('#couponInput', 'BADCODE')
    pg.click('[data-apply-coupon]')
    wait(pg, 200)
    check('invalid coupon shows error', 'is-err' in pg.get_attribute('#couponMsg', 'class') and 'معتبر نیست' in pg.inner_text('#couponMsg'), pg.inner_text('#couponMsg'))
    # TEHRAN coupon -> free shipping
    pg.fill('#couponInput', 'tehran')
    pg.click('[data-apply-coupon]')
    wait(pg, 250)
    check('TEHRAN coupon applies', 'is-ok' in pg.get_attribute('#couponMsg', 'class'), pg.inner_text('#couponMsg'))
    rows = summary()
    check('TEHRAN makes shipping free', any('هزینه ارسال' in r and 'رایگان' in r for r in rows), rows)
    pg.click('[data-remove-coupon]')
    wait(pg, 200)
    check('remove coupon clears state', pg.evaluate("() => document.querySelector('[data-remove-coupon]').hidden === true"))
    # NAMAD10
    pg.fill('#couponInput', 'namad10')
    pg.click('[data-apply-coupon]')
    wait(pg, 250)
    rows = summary()
    check('NAMAD10 discount line shown', any('تخفیف کد NAMAD10' in r for r in rows), rows)
    cart_data = storage(pg, 'namad_cart')
    prices = {str(p['id']): p['price'] for p in pg.evaluate("() => window.NAMAD.products")}
    sub = sum(prices[x['id']] * x['qty'] for x in cart_data)
    disc = min(round(sub * 10 / 100), 3000000)
    disc = round(disc / 1000) * 1000
    ship = 0 if (sub - disc) >= 5000000 else 750000
    total = sub - disc + ship
    nums = [first_num(r) if first_num(r) is not None else (0 if 'رایگان' in r else None) for r in rows]
    check('summary totals match formula', nums == [sub, disc, ship, total], (nums, [sub, disc, ship, total]))
    lines_before = len(rows)
    pg.check('#ckTerms', force=True)
    pg.click('#checkoutForm button[type="submit"]')
    wait(pg, 700)
    check('order success visible', pg.evaluate("() => document.querySelector('#orderSuccess').hidden === false"))
    check('checkout area hidden after order', pg.evaluate("() => document.querySelector('#checkoutArea').hidden === true"))
    code = pg.inner_text('[data-order-code]')
    check('order code pattern', bool(re.match(r'^NM-[۰-۹]{6}$', code.strip())), code)
    detail = pg.inner_text('[data-order-detail]')
    check('order detail mentions method and total', 'پیک تهران' in detail and 'ثبت شد' in detail, detail[:120])
    check('cart emptied after order', (storage(pg, 'namad_cart') or []) == [], storage(pg, 'namad_cart'))
    check('coupon cleared after order', storage(pg, 'namad_coupon') in (None, ''), storage(pg, 'namad_coupon'))

    # ---------------- auth ----------------
    pg.goto(BASE + 'loginRegister/index.html', wait_until='load')
    wait(pg, 300)
    pg.click('#otpForm button[type="submit"]')
    wait(pg, 200)
    check('OTP empty phone error', len(pg.inner_text('#otpPhoneError').strip()) > 3, pg.inner_text('#otpPhoneError'))
    pg.fill('#otpPhone', '09125551122')
    pg.click('#otpForm button[type="submit"]')
    wait(pg, 300)
    check('OTP step 2 shown', pg.evaluate("() => document.querySelector('#otpStep2').hidden === false && document.querySelector('#otpStep1').hidden === true"))
    check('OTP phone shown', first_num(pg.inner_text('#otpPhoneShown')) == 9125551122, pg.inner_text('#otpPhoneShown'))
    pg.fill('#otpCode', '000000')
    pg.click('#otpVerifyForm button[type="submit"]')
    wait(pg, 200)
    check('OTP wrong code error', 'درست نیست' in pg.inner_text('#otpCodeError'), pg.inner_text('#otpCodeError'))
    pg.fill('#otpCode', '123456')
    pg.click('#otpVerifyForm button[type="submit"]')
    wait(pg, 300)
    check('OTP done shown', pg.evaluate("() => document.querySelector('#otpDone').hidden === false && document.querySelector('#otpStep2').hidden === true"))
    pg.click('[data-auth-tab="pass"]')
    wait(pg, 200)
    check('pass tab shows panel', pg.evaluate("() => document.querySelector('[data-auth-panel=\"pass\"]').hidden === false && document.querySelector('[data-auth-panel=\"otp\"]').hidden === true"))
    pg.fill('#passPhone', '09125551122')
    pg.fill('#passPassword', '1234')
    pg.click('#passForm button[type="submit"]')
    wait(pg, 300)
    check('pass login done shown', pg.evaluate("() => document.querySelector('#passDone').hidden === false"))

    # ---------------- after sales ----------------
    pg.goto(BASE + 'AfterSalesService/index.html', wait_until='load')
    wait(pg, 300)
    pg.click('[data-serial-chip="NM-1403-0451"]')
    wait(pg, 250)
    rt = pg.inner_text('#serialResult')
    check('serial active lookup', 'آرمان رضایی' in rt and 'فعال' in rt, rt[:100])
    pg.click('[data-serial-chip="NM-1402-0098"]')
    wait(pg, 250)
    rt = pg.inner_text('#serialResult')
    check('serial expired lookup', 'منقضی' in rt and 'امیر حسینی' in rt, rt[:100])
    pg.fill('#serialInput', 'NM-0000-0000')
    pg.click('#serialForm button[type="submit"]')
    wait(pg, 250)
    check('serial unknown error', 'ثبت نشده' in pg.inner_text('#serialResult'), pg.inner_text('#serialResult')[:100])
    pg.goto(BASE + 'AfterSalesService/index.html?serial=NM-1404-1027', wait_until='load')
    wait(pg, 350)
    check('serial query param auto lookup', 'سارا محمدی' in pg.inner_text('#serialResult'), pg.inner_text('#serialResult')[:80])

    # ---------------- bulk ----------------
    pg.goto(BASE + 'BulkPurchase/index.html', wait_until='load')
    wait(pg, 300)
    opts = pg.evaluate("() => [...document.querySelectorAll('#bulkProduct option')].filter(o => o.value).map(o => o.value)")
    check('bulk product options populated', len(opts) >= 20, len(opts))
    pg.select_option('#bulkProduct', opts[0])
    pg.fill('#bulkQty', '30')
    pg.click('#bulkForm button[type="submit"]')
    wait(pg, 300)
    check('bulk table shows row', pg.locator('#bulkTableBody tr').count() == 1)
    check('bulk table wrap visible', pg.evaluate("() => document.querySelector('#bulkTableWrap').hidden === false"))
    check('bulk total qty 30', first_num(pg.inner_text('#bulkTotalQty')) == 30, pg.inner_text('#bulkTotalQty'))
    check('bulk tier 25 active', pg.evaluate("() => document.querySelector('[data-tier-min=\"25\"]').classList.contains('is-active') && !document.querySelector('[data-tier-min=\"50\"]').classList.contains('is-active')"))
    check('bulk note 12 percent', '۱۲' in pg.inner_text('#bulkTierNote'), pg.inner_text('#bulkTierNote'))
    check('bulk discount has minus', '−' in pg.inner_text('#bulkDiscount'), pg.inner_text('#bulkDiscount'))
    bstore = storage(pg, 'namad_bulk')
    check('bulk saved to storage', isinstance(bstore, list) and bstore and bstore[0]['qty'] == 30, bstore)
    # request form requires an item
    pg.fill('#brName', 'شرکت پوشاک آرمان')
    pg.fill('#brPhone', '02191004606')
    pg.fill('#brCity', 'تهران')
    pg.fill('#brNote', 'تحویل تا پایان ماه')
    pg.click('#bulkRequestForm button[type="submit"]')
    wait(pg, 500)
    check('bulk request success visible', pg.evaluate("() => { const s = document.querySelector('#bulkRequestForm').closest('[data-form-scope]').querySelector('[data-form-success]'); return s && s.hidden === false; }"))
    hid = pg.input_value('#bulkSummaryField')
    check('bulk hidden summary filled', '× 30' in hid or '۳۰' in hid or '30' in hid, hid[:80])

    # ---------------- contact form ----------------
    pg.goto(BASE + 'contact/index.html', wait_until='load')
    wait(pg, 300)
    pg.fill('#ctName', 'آرمان رضایی')
    pg.fill('#ctPhone', '09125551122')
    if pg.locator('#ctSubject').count():
        pg.select_option('#ctSubject', index=1)
    pg.fill('#ctMsg', 'سلام، درباره سایزبندی کت‌وشلوار سوال داشتم.')
    pg.click('form[data-demo-form] button[type="submit"] >> nth=0')
    wait(pg, 500)
    check('contact form success visible', pg.evaluate("() => { const f = document.querySelector('form[data-demo-form]'); const s = f.closest('[data-form-scope]').querySelector('[data-form-success]'); return s && s.hidden === false; }"))

    # ---------------- blogs ----------------
    pg.goto(BASE + 'blogs/index.html', wait_until='load')
    wait(pg, 300)
    check('blog filters count 5', pg.locator('[data-blog-filter]').count() == 5)
    cats = pg.evaluate("() => [...new Set([...document.querySelectorAll('[data-blog-cat]')].map(e => e.getAttribute('data-blog-cat')))]")
    pick = cats[-1]
    pg.click('[data-blog-filter="%s"]' % pick)
    wait(pg, 250)
    vis = pg.evaluate("() => [...document.querySelectorAll('[data-blog-cat]')].filter(e => !e.hidden).map(e => e.getAttribute('data-blog-cat'))")
    check('blog filter shows only picked cat', len(vis) > 0 and all(v == pick for v in vis), (pick, vis))
    pg.click('[data-blog-filter="all"]')
    wait(pg, 200)
    vis_all = pg.evaluate("() => [...document.querySelectorAll('[data-blog-cat]')].filter(e => !e.hidden).length")
    check('blog filter all restores 9', vis_all == 9, vis_all)

    # ---------------- gallery + lightbox ----------------
    pg.goto(BASE + 'gallery/index.html', wait_until='load')
    wait(pg, 300)
    total_g = pg.locator('.gallery-item').count()
    check('gallery has 18 items', total_g == 18, total_g)
    pg.click('[data-gallery-filter="product"]')
    wait(pg, 300)
    vis_g = pg.evaluate("() => [...document.querySelectorAll('.gallery-item')].filter(e => !e.hidden).length")
    check('gallery filter narrows items', 0 < vis_g < 18, vis_g)
    pg.click('[data-gallery-filter="all"]')
    wait(pg, 300)
    vis_g2 = pg.evaluate("() => [...document.querySelectorAll('.gallery-item')].filter(e => !e.hidden).length")
    check('gallery all restores 18', vis_g2 == 18, vis_g2)
    pg.click('.gallery-item >> nth=0')
    wait(pg, 500)
    check('lightbox opens', pg.evaluate("() => { const l = document.querySelector('#lightbox'); return !l.hidden && l.classList.contains('is-open'); }"))
    lsrc = pg.get_attribute('#lightboxImg', 'src') or ''
    check('lightbox image set', 'assets/images' in lsrc or 'pinterest' in lsrc, lsrc[:80])
    pg.keyboard.press('ArrowLeft')
    wait(pg, 300)
    lsrc2 = pg.get_attribute('#lightboxImg', 'src') or ''
    check('lightbox arrow navigates', lsrc2 != lsrc, (lsrc[-30:], lsrc2[-30:]))
    pg.keyboard.press('Escape')
    wait(pg, 550)
    check('lightbox closes on Escape', pg.evaluate("() => document.querySelector('#lightbox').hidden === true"))

    # ---------------- serial console errors ----------------
    check('no console/page errors in desktop flows', len(errs) == 0, errs[:4])
    ctx.close()

    # ---------------- mobile context ----------------
    mctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2)
    mp = mctx.new_page()
    merrs = []
    mp.on('console', lambda m: merrs.append(m.text[:160]) if m.type == 'error' else None)
    mp.on('pageerror', lambda e: merrs.append('PAGEERR ' + str(e)[:160]))
    mp.goto(BASE + 'index.html', wait_until='load')
    wait(mp, 400)
    check('mobile bottom nav visible', mp.locator('.mobile-bottom-nav').is_visible())
    check('mobile bottom nav has 4 links', mp.locator('.mobile-bottom-nav a').count() == 4, mp.locator('.mobile-bottom-nav a').count())
    check('desktop header nav hidden on mobile', not mp.locator('.main-nav').is_visible())
    mp.click('[data-open-menu] >> nth=0')
    wait(mp, 500)
    check('mobile nav drawer opens', mp.evaluate("() => { const n = document.querySelector('#mobileNav'); return !n.hidden && n.classList.contains('is-open'); }"))
    mp.keyboard.press('Escape')
    wait(mp, 550)
    check('mobile nav closes on Escape', mp.evaluate("() => document.querySelector('#mobileNav').hidden === true"))
    mp.click('.product-card [data-quick-view] >> nth=0')
    wait(mp, 450)
    check('mobile quick view opens', mp.evaluate("() => document.querySelector('#quickView').classList.contains('is-open')"))
    mp.click('#quickView [data-qv-add]')
    wait(mp, 300)
    check('mobile quick view add works', mp.inner_text('[data-cart-count] >> nth=0') == '۱', mp.inner_text('[data-cart-count] >> nth=0'))
    mp.keyboard.press('Escape')
    wait(mp, 500)
    mp.click('.mobile-bottom-nav a[aria-label*="سبد"], .mobile-bottom-nav a >> nth=1')
    wait(mp, 600)
    check('mobile bottom nav navigates', 'basket' in mp.url, mp.url)
    check('no console errors on mobile flows', len(merrs) == 0, merrs[:3])
    mctx.close()

    # ---------------- file:// context ----------------
    fctx = b.new_context(viewport={'width': 1366, 'height': 900})
    fp = fctx.new_page()
    ferrs = []
    fp.on('pageerror', lambda e: ferrs.append(str(e)[:160]))
    root_file = 'file:///C:/Users/USER/OneDrive/Desktop/namad/'
    fp.goto(root_file + 'index.html', wait_until='load')
    wait(fp, 1200)
    w = fp.evaluate("""() => { const mk = (ff) => { const s=document.createElement('span'); s.style.cssText='position:absolute;visibility:hidden;font-size:40px;white-space:nowrap;font-family:'+ff; s.textContent='کت و شلوار مردانه نمد'; document.body.appendChild(s); const w=s.getBoundingClientRect().width; s.remove(); return w; }; return [mk('Vazirmatn'), mk('Tahoma')]; }""")
    check('file:// embedded Vazirmatn active', abs(w[0] - w[1]) > 2, w)
    fp.click('.product-card .card-add:not([disabled]) >> nth=0')
    wait(fp, 300)
    check('file:// add to cart works', first_num(fp.inner_text('[data-cart-count] >> nth=0')) == 1, fp.inner_text('[data-cart-count] >> nth=0'))
    fp.click('header [data-open-cart]')
    wait(fp, 450)
    check('file:// cart drawer opens with line', fp.locator('#cartDrawerBody .cart-line').count() == 1)
    fp.click('#cartDrawer a[href*="basket"] >> nth=0')
    fp.wait_for_load_state('load')
    wait(fp, 400)
    check('file:// navigate to basket page', 'basket/index.html' in fp.url, fp.url)
    check('file:// basket renders saved line', fp.locator('#cartPageContent .cart-row').count() == 1)
    fp.click('#cartPageContent a[href*="invoice"] >> nth=0')
    fp.wait_for_load_state('load')
    wait(fp, 500)
    check('file:// navigate to invoice', 'basket/invoice/index.html' in fp.url and fp.locator('#checkoutItems .checkout-item').count() == 1, fp.url)
    fp.click('.product-card >> nth=0') if fp.locator('.product-card').count() else None
    fp.goto(root_file + 'products/index.html', wait_until='load')
    wait(fp, 400)
    check('file:// products listing renders', fp.locator('[data-shop-grid] .product-card').count() >= 12)
    fp.goto(root_file + '404.html', wait_until='load')
    wait(fp, 300)
    check('file:// 404 page styled', fp.locator('.error-page').count() == 1)
    check('no page errors on file:// flows', len(ferrs) == 0, ferrs[:3])
    fctx.close()
    b.close()

fails = [r for r in results if not r[0]]
print('checks run:', len(results), 'passed:', len(results) - len(fails), 'failed:', len(fails))
for ok, name, info in fails:
    print('  FAILED:', name, '|', info)
