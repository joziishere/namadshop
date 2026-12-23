# -*- coding: utf-8 -*-
"""Second level checks: JS DOM contracts, article word counts, data.js, sitemap, mojibake."""
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, os.path.dirname(__file__))
import kit  # noqa

errs = []


def rd(p):
    return io.open(os.path.join(ROOT, p.replace('/', os.sep)), encoding='utf-8').read()


def need(page, html, *subs):
    for s in subs:
        if s not in html:
            errs.append('%s: missing %s' % (page, s))


# ---------- home
h = rd('index.html')
need('index', h, 'data-hero', 'data-hero-prev', 'data-hero-next', 'data-hero-go', 'hero-slide', 'data-countdown', 'data-days', 'data-cd-')
if h.count('data-hero-go') != 3:
    errs.append('index: hero-go count %d' % h.count('data-hero-go'))
if h.count('hero-slide--') != 2 or 'hero-slide is-active' not in h:
    errs.append('index: hero slides missing')

# ---------- shop
h = rd('products/index.html')
need('products', h, 'data-shop-grid', 'data-shop-mode="all"', 'id="shopSidebar"', 'name="cat"', 'name="color"', 'name="size"',
     'id="priceMin"', 'id="priceMax"', 'id="onlyStock"', 'id="shopSearch"', 'id="shopSort"', 'data-apply-price', 'data-load-more',
     'data-shop-count', 'data-active-filters', 'id="filterOverlay"', 'data-open-filters', 'data-clear-filters',
     'value="best"', 'value="cheap"', 'value="expensive"', 'value="discount"')
h = rd('products/suits/index.html')
need('cats/suits', h, 'data-shop-mode="match"', 'data-shop-cats="suits"', 'cat-hero')

# ---------- products
for p in kit.PRODUCTS:
    page = 'product/%s/index.html' % p['slug']
    h = rd(page)
    need(page, h, 'data-product="%d"' % p['id'], 'class="product-layout"', 'id="galleryMainImg"', 'id="zoomBtn"', 'data-gallery-thumb',
         'data-selected-size', 'data-selected-color', 'id="optionError"', 'data-product-qty', 'data-product-dec', 'data-product-inc',
         'data-product-add', 'data-wishlist="%d"' % p['id'], 'data-compare', '"@type":"Product"', '"priceCurrency":"IRT"',
         '"@type":"BreadcrumbList"')
    if h.count('data-gallery-thumb') != 3:
        errs.append('%s: thumbs %d' % (page, h.count('data-gallery-thumb')))
    if h.count('data-size="') != len(p['sizes']):
        errs.append('%s: sizes %d vs %d' % (page, h.count('data-size="'), len(p['sizes'])))
    if h.count('data-color="') != len(p['colors']):
        errs.append('%s: colors %d vs %d' % (page, h.count('data-color="'), len(p['colors'])))

# ---------- basket / invoice / compare
h = rd('basket/index.html')
need('basket', h, 'id="cartPageContent"')
h = rd('basket/invoice/index.html')
need('invoice', h, 'id="checkoutArea"', 'id="checkoutForm"', 'id="ckName"', 'id="ckPhone"', 'id="ckCity"', 'id="ckPostal"',
     'id="ckAddress"', 'id="ckNote"', 'name="shipping"', 'value="post"', 'value="courier"', 'value="pickup"', 'name="payment"',
     'id="ckTerms"', 'id="orderSuccess"', 'id="checkoutItems"', 'id="checkoutSummaryLines"', 'id="shipFreeHint"',
     'id="couponInput"', 'data-apply-coupon', 'data-remove-coupon', 'id="couponMsg"', 'data-order-code', 'data-order-detail')
if h.count('name="shipping"') != 3:
    errs.append('invoice: shipping radios %d' % h.count('name="shipping"'))
if h.count('name="payment"') != 2:
    errs.append('invoice: payment radios %d' % h.count('name="payment"'))
h = rd('compare/index.html')
need('compare', h, 'id="compareArea"', 'data-compare-clear')

# ---------- auth
h = rd('loginRegister/index.html')
need('auth', h, 'data-auth-tab="otp"', 'data-auth-tab="pass"', 'data-auth-panel="otp"', 'data-auth-panel="pass"', 'id="otpStep1"',
     'id="otpForm"', 'id="otpPhone"', 'id="otpPhoneError"', 'id="otpStep2"', 'id="otpPhoneShown"', 'id="otpVerifyForm"',
     'id="otpCode"', 'id="otpCodeError"', 'id="otpResend"', 'id="otpDone"', 'id="passForm"', 'id="passPhone"',
     'id="passPassword"', 'id="passError"', 'id="passDone"')

# ---------- after sales
h = rd('AfterSalesService/index.html')
need('aftersales', h, 'id="serialForm"', 'id="serialInput"', 'id="serialResult"', 'data-serial-chip="NM-1403-0451"',
     'data-serial-chip="NM-1404-1027"', 'data-serial-chip="NM-1402-0098"')
if '%s' in h:
    errs.append('aftersales: leftover %s')

# ---------- bulk
h = rd('BulkPurchase/index.html')
need('bulk', h, 'id="bulkForm"', 'id="bulkProduct"', 'id="bulkQty"', 'id="bulkEmpty"', 'id="bulkTableWrap"', 'id="bulkTableBody"',
     'id="bulkTotalQty"', 'id="bulkRawTotal"', 'id="bulkDiscount"', 'id="bulkTotal"', 'id="bulkTierNote"',
     'data-tier-min="10"', 'data-tier-min="25"', 'data-tier-min="50"', 'id="bulkRequestForm"', 'id="bulkSummaryField"',
     'data-demo-form', 'data-form-scope', 'data-form-success')
if h.count('data-tier-min=') != 3:
    errs.append('bulk: tiers')
if h.count('<option value="') < 20:
    errs.append('bulk: product options %d' % h.count('<option value="'))

for page in ('consultation/index.html', 'contact/index.html', 'suggestions/index.html', 'employment/index.html'):
    h = rd(page)
    need(page, h, 'data-form-scope', 'data-demo-form', 'data-form-success', 'type="submit"')

# ---------- blogs
h = rd('blogs/index.html')
need('blogs', h, 'data-blog-filter="all"', 'data-blog-cat=', 'blog-featured')
if h.count('data-blog-filter=') != 5:
    errs.append('blogs: filters %d' % h.count('data-blog-filter='))
if h.count('data-blog-cat=') < 9:
    errs.append('blogs: blog cards %d' % h.count('data-blog-cat='))
for post in kit.POSTS:
    page = 'blogs/%s/index.html' % post['slug']
    h = rd(page)
    need(page, h, 'class="article-body"', 'class="article-aside"', '"@type":"Article"', '"@type":"BreadcrumbList"', 'article-cover')
    m = re.search(r'<article class="article-body">(.*?)</article>', h, re.S)
    txt = re.sub(r'<[^>]+>', ' ', m.group(1))
    n = len([w for w in txt.split() if w.strip()])
    print('  words %-28s %d' % (post['slug'], n))
    if not (400 <= n <= 620):
        errs.append('%s: article words %d' % (page, n))

# ---------- gallery
h = rd('gallery/index.html')
need('gallery', h, 'data-gallery-filter="all"', 'data-lightbox', 'data-src=', 'data-title=', 'data-caption=')
if h.count('class="gallery-item"') != 18:
    errs.append('gallery: items %d' % h.count('class="gallery-item"'))

# ---------- profile
h = rd('profile/liked/index.html')
need('liked', h, 'data-wishlist-grid', 'data-wishlist-empty', 'data-logout', 'aria-current="page"')
for page in ('profile/index.html', 'profile/accountorder/index.html', 'profile/addresses/index.html', 'profile/editprofile/index.html',
             'profile/wallet/index.html', 'profile/wallet/pickup/index.html', 'profile/score/index.html', 'profile/score/history/index.html',
             'profile/waranties/index.html', 'profile/installs/index.html', 'profile/packages/index.html', 'profile/userProduct/index.html',
             'profile/BulkPurchase/index.html'):
    h = rd(page)
    need(page, h, 'class="profile-layout"', 'class="profile-side"', 'class="profile-nav"', 'data-logout', 'aria-current="page"', 'noindex')

# ---------- faq & info heroes
h = rd('faq/index.html')
need('faq', h, '"@type":"FAQPage"', 'class="accordion-item"', 'class="faq-side"')
if h.count('class="accordion-item"') < 8:
    errs.append('faq: items')
for page in ('about/index.html', 'about/ceo-message/index.html', 'about/company-introduction/index.html', 'about/production-line/index.html',
             'contact/index.html', 'guid/index.html', 'returncondition/index.html', 'terms/index.html', 'brand/index.html',
             'brand/lcman/index.html', 'news/index.html', 'services/index.html', 'sets/index.html', 'employment/index.html'):
    h = rd(page)
    if 'page-hero__title' not in h and 'brand-hero' not in h:
        errs.append('%s: no page hero' % page)

# ---------- data.js
d = rd('assets/js/data.js')
js = d[d.index('{'):d.rindex('}') + 1]
data = json.loads(js)
if len(data['products']) != 29:
    errs.append('data.js products %d' % len(data['products']))
ids = set(str(p['id']) for p in data['products'])
for pid in ('35', '58', '49', '28'):
    if pid not in ids:
        errs.append('data.js missing %s' % pid)
for p in data['products']:
    for k in ('id', 'name', 'price', 'old', 'cat', 'img_path', 'slug', 'sizes', 'sold', 'colors', 'inStock', 'look', 'added', 'sales', 'short', 'specs'):
        if k not in p:
            errs.append('data.js product %s missing %s' % (p.get('id'), k))

# ---------- sitemap & robots
sm = rd('sitemap.xml')
locs = re.findall(r'<loc>(.*?)</loc>', sm)
print('sitemap urls:', len(locs))
for bad in ('basket', 'invoice', 'compare', 'loginRegister', 'profile', '404'):
    if any(bad in l for l in locs):
        errs.append('sitemap contains %s' % bad)
rb = rd('robots.txt')
if 'Sitemap: https://namad.shop/sitemap.xml' not in rb:
    errs.append('robots sitemap line')

# ---------- mojibake / dashes in all html
for dirpath, dirnames, filenames in os.walk(ROOT):
    rel = os.path.relpath(dirpath, ROOT).replace(os.sep, '/')
    if rel.startswith(('_build', '_tmp', 'assets', '.git')):
        continue
    if 'index.html' in filenames:
        t = io.open(os.path.join(dirpath, 'index.html'), encoding='utf-8').read()
        for ch in ('\ufffd', 'Ø', 'Ù', 'Ã', 'Â'):
            if ch in t:
                errs.append('%s: mojibake char %r' % (rel, ch))
        if '—' in t or '–' in t:
            errs.append('%s: dash in html source' % rel)

print('errors:', len(errs))
for x in errs[:80]:
    print('  E', x)
