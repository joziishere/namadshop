# -*- coding: utf-8 -*-
"""Shared shell, icons and small helpers for the Namad static site generator."""
import json, os, posixpath
from urllib.parse import quote

import data_products as DP

SITE = 'https://namad.shop/'
BASE_TITLE = 'نمد'
OG_IMAGE = 'assets/images/brand/og-image.jpg'

PHONES = {
    'support1': ('۰۲۱۵۵۸۸۷۴۷', '+98215588747'),
    'support2': ('۰۲۱۵۵۵۲۲۱۴', '+98215552214'),
    'sales': ('۰۲۱۹۱۰۰۴۶۰۶', '+982191004606'),
    'mobile': ('۰۹۱۲۵۵۵۱۱۲۲', '+989125551122'),
}
EMAIL = 'info@cavinik.com'
ADDRESS = 'تهران، سهروردی، کوچه فرهاد، پلاک ۴'
ADDRESS_LAT = '35.7658757'
ADDRESS_LNG = '51.4798689'
OSM_URL = ('https://www.openstreetmap.org/?mlat=35.7658757&mlon=51.4798689#map=17/'
           '35.7658757/51.4798689')
SOCIALS = [
    ('instagram', 'اینستاگرام نمد', 'https://instagram.com/'),
    ('telegram', 'تلگرام نمد', 'https://telegram.org/'),
    ('whatsapp', 'واتساپ نمد', 'https://wa.me/'),
    ('x', 'ایکس (توییتر) نمد', 'https://x.com/'),
    ('youtube', 'یوتیوب نمد', 'https://youtube.com/'),
    ('bale', 'بله نمد', 'https://ble.ir/'),
    ('eitaa', 'ایتا نمد', 'https://eitaa.com/'),
]

ROUTES = set()          # filled by build.py before pages are rendered
CUR = ''                # current output file (posix, relative to root)
LINKS = []              # (from_file, raw_href) captured for validation

FA_DIGITS = '۰۱۲۳۴۵۶۷۸۹'


def fa(value):
    return ''.join(FA_DIGITS[int(c)] if c.isdigit() else c for c in str(value))


def fa_num(n):
    n = int(round(n or 0))
    s = '{:,}'.format(abs(n)).replace(',', '٬')
    return fa(('-' if n < 0 else '') + s)


def toman(n):
    return fa_num(n) + ' تومان'


def e(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;').replace("'", '&#39;'))


def enc_path(path):
    keep = "/:@?=&+#!,;'()-._~"
    return quote(path, safe=keep)


def out_file(route):
    route = route.strip('/')
    return 'index.html' if not route else route + '/index.html'


def prefix_for(route):
    route = route.strip('/')
    return '' if not route else '../' * (route.count('/') + 1)


def asset(path):
    """Relative URL from the current page to a root level asset."""
    depth = CUR.count('/') if CUR else 0
    return enc_path('../' * depth + path.lstrip('/'))


def url(route, query='', fragment=''):
    key = route.strip('/')
    assert key in ROUTES, 'unknown route: %r' % route
    target = out_file(key)
    base = posixpath.dirname(CUR) if CUR else ''
    rel = posixpath.relpath(target, base or '.')
    if not rel.startswith('.'):
        rel = './' + rel if base == '' and False else rel
    href = enc_path(rel)
    if query:
        href += ('&' if '?' in href else '?') + enc_path(query)
    if fragment:
        href += '#' + fragment
    return href


def abs_url(route):
    key = route.strip('/')
    if not key:
        return SITE
    return SITE + quote(key + '/', safe='/')


def img_meta():
    try:
        with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                               '_tmp', 'image_meta.json'), encoding='utf-8') as fh:
            return json.load(fh)
    except Exception:
        return {}


META = img_meta()

ICONS = {
    'heart': '<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8Z"/>',
    'bag': '<path d="M6 8h12l1 12H5L6 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    'eye': '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>',
    'plus': '<path d="M12 5v14M5 12h14"/>',
    'minus': '<path d="M5 12h14"/>',
    'trash': '<path d="M4 7h16M9 7V5h6v2M6 7l1 13h10l1-13M10 11v5M14 11v5"/>',
    'check': '<path d="m5 12 4.5 4.5L19 7"/>',
    'arrowLeft': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    'arrowRight': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'arrowUp': '<path d="M12 19V5M6 11l6-6 6 6"/>',
    'compare': '<path d="M8 4 4 8l4 4M4 8h14M16 20l4-4-4-4M20 16H6"/>',
    'close': '<path d="M6 6l12 12M18 6 6 18"/>',
    'info': '<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>',
    'truck': '<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7z"/><circle cx="7" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>',
    'shield': '<path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>',
    'zoom': '<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2M11 8.5v5M8.5 11h5"/>',
    'star': '<path d="m12 3 2.7 5.7 6.2.8-4.6 4.3 1.2 6.1L12 17l-5.5 3 1.2-6.2L3.1 9.5l6.2-.8L12 3Z"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
    'home': '<path d="M4 11 12 4l8 7v9h-5v-6H9v6H4v-9Z"/>',
    'grid': '<rect x="4" y="4" width="7" height="7" rx="1"/><rect x="13" y="4" width="7" height="7" rx="1"/><rect x="4" y="13" width="7" height="7" rx="1"/><rect x="13" y="13" width="7" height="7" rx="1"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6.5 8-6.5s8 2.5 8 6.5"/>',
    'phone': '<path d="M6 3h3l2 5-2.5 1.5a12 12 0 0 0 6 6L16 13l5 2v3c0 1.2-1 2-2.2 2C10.6 19.4 4.6 13.4 4 5.2 4 4 4.8 3 6 3Z"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m4 7 8 6 8-6"/>',
    'pin': '<path d="M12 21s7-6.2 7-11.5a7 7 0 1 0-14 0C5 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    'refresh': '<path d="M4 12a8 8 0 0 1 13.7-5.6L20 8M20 4v4h-4M20 12a8 8 0 0 1-13.7 5.6L4 16M4 20v-4h4"/>',
    'gift': '<rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v9h14v-9M12 8v13M12 8c-1.5-3-5-4-6-2s2 3 6 2Zm0 0c1.5-3 5-4 6-2s-2 3-6 2Z"/>',
    'download': '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    'map': '<path d="m9 4 6 2 5-2v14l-5 2-6-2-5 2V6l5-2Zm0 0v14m6-12v14"/>',
    'external': '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
    'chevronDown': '<path d="m6 9 6 6 6-6"/>',
    'filter': '<path d="M4 6h16M7 12h10M10 18h4"/>',
    'lock': '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
    'wallet': '<path d="M4 7h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2h11"/><circle cx="16.5" cy="13.5" r="1.2"/>',
    'box': '<path d="m12 3 8 4.5v9L12 21l-8-4.5v-9L12 3Z"/><path d="m4 7.5 8 4.5 8-4.5M12 12v9"/>',
    'scissors': '<circle cx="6" cy="7" r="2.5"/><circle cx="6" cy="17" r="2.5"/><path d="M8 8.5 20 18M8 15.5 20 6"/>',
    'ruler': '<rect x="3" y="8" width="18" height="8" rx="1"/><path d="M7 8v3M11 8v3M15 8v3M19 8v3"/>',
    'coffee': '<path d="M5 9h11v7a4 4 0 0 1-4 4H9a4 4 0 0 1-4-4V9Zm11 1h2a2.5 2.5 0 0 1 0 5h-2M8 3v3M12 3v3"/>',
    'instagram': '<rect x="4" y="4" width="16" height="16" rx="4.5"/><circle cx="12" cy="12" r="3.6"/><circle cx="17" cy="7" r="1" fill="currentColor" stroke="none"/>',
    'telegram': '<path d="m21 4-3 16-6-4.5L9 18l.5-4.8L19 6 7 12.5 3 11l18-7Z"/>',
    'whatsapp': '<path d="M20 11.5a8 8 0 0 1-11.8 7L4 20l1.6-4A8 8 0 1 1 20 11.5Z"/><path d="M9 9c.4 2.4 2.6 4.6 5 5l1-1.4 1.6.9c-.2 1.2-1.1 1.9-2.4 1.8-3.2-.3-5.8-2.9-6.1-6.1-.1-1 .6-1.9 1.6-2.1l.8 1.5L9 9Z"/>',
    'x': '<path d="M4 4l16 16M20 4 4 20"/>',
    'youtube': '<rect x="3" y="6" width="18" height="12" rx="4"/><path d="m10 9.5 5 2.5-5 2.5v-5Z"/>',
    'bale': '<path d="M4 12a8 8 0 1 1 14 5.3L20 20l-3.8-1A8 8 0 0 1 4 12Z"/><path d="M8.5 11.5h.01M12 11.5h.01M15.5 11.5h.01"/>',
    'eitaa': '<circle cx="12" cy="12" r="8.5"/><path d="M8.5 12.2 11 14.7l4.5-5"/>',
}


def icon(name, cls=''):
    path = ICONS[name]
    extra = ' ' + cls if cls else ''
    return ('<svg class="icon' + extra + '" aria-hidden="true" focusable="false" viewBox="0 0 24 24" '
            'fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" '
            'stroke-linejoin="round">' + path + '</svg>')


def arrow_left():
    return icon('arrowLeft', 'icon--arrow')


def arrow_right():
    return icon('arrowRight', 'icon--arrow')


def link_more(route, label, arrow=True, query='', cls='link-more'):
    return '<a class="%s" href="%s">%s%s</a>' % (
        cls, url(route, query), '<span>%s</span>' % e(label), arrow_left() if arrow else '')


def breadcrumbs(items, cls='breadcrumbs'):
    """items: list of (label, route or None)."""
    parts = []
    for i, (label, route) in enumerate(items):
        if i:
            parts.append('<span class="sep" aria-hidden="true">/</span>')
        if route is None:
            parts.append('<span aria-current="page">%s</span>' % e(label))
        else:
            parts.append('<a href="%s">%s</a>' % (url(route), e(label)))
    return '<nav class="%s" aria-label="مسیر صفحه">%s</nav>' % (cls, ''.join(parts))


# ---------------------------------------------------------------------------
# catalogue helpers
# ---------------------------------------------------------------------------
PRODUCTS = []
for _p in DP.PRODUCTS:
    p = dict(_p)
    p['old'] = int(p.get('old') or 0)
    for k in ('name', 'short'):
        p[k] = p[k].replace('–', ' و ').replace('—', ' و ')
    p['long'] = [t.replace('–', ' و ').replace('—', ' و ') for t in p['long']]
    p['inStock'] = bool(p.get('inStock', p['price'] > 0))
    p['img_path'] = 'assets/images/products/' + p['img']
    PRODUCTS.append(p)
P_BY_ID = {p['id']: p for p in PRODUCTS}
P_BY_SLUG = {p['slug']: p for p in PRODUCTS}
CATS = DP.CATS
CAT_BY_KEY = {c['key']: c for c in CATS}
CAT_PAGES = DP.CATEGORY_PAGES
CAT_PAGE_BY_SLUG = {c['slug']: c for c in CAT_PAGES}
POSTS = DP.POSTS
POST_BY_SLUG = {x['slug']: x for x in POSTS}
FAQS = DP.FAQS


def cat_name(p_or_key):
    key = p_or_key if isinstance(p_or_key, str) else p_or_key['cat']
    return CAT_BY_KEY[key]['name']


def cat_count(key):
    return sum(1 for p in PRODUCTS if p['cat'] == key)


def product_route(p):
    return 'product/' + p['slug']


def cat_route(slug):
    return 'products/' + slug


def post_route(slug):
    return 'blogs/' + slug


def is_in_stock(p):
    return bool(p['inStock']) and p['price'] > 0


def discount_pct(p):
    return round((p['old'] - p['price']) / p['old'] * 100) if p['old'] > p['price'] and p['old'] > 0 else 0


BEST_IDS = [p['id'] for p in sorted(PRODUCTS, key=lambda x: -(x.get('sales') or 0))[:5]]
NEW_IDS = [p['id'] for p in sorted(PRODUCTS, key=lambda x: x.get('added') or '', reverse=True)[:6]]


def p_code(p):
    return fa_num(p['id'])


def img_tag(path, alt, w, h, cls='', eager=False):
    return ('<img src="%s" alt="%s" width="%d" height="%d" %sloading="%s" decoding="async">' % (
        asset(path), e(alt), w, h, ('class="%s" ' % cls) if cls else '',
        'eager' if eager else 'lazy'))


def pin_path(name):
    if name.startswith('assets/'):
        return name
    return 'assets/images/pinterest/' + (name if name.endswith('.webp') else name + '.webp')


def pin_dims(name):
    key = name.replace('assets/images/pinterest/', '').replace('.webp', '')
    m = META.get('pin:' + key.replace('p-', ''))
    if m:
        return m['w'], m['h']
    return 900, 1350


def pin_img(name, alt, cls='', eager=False):
    path = pin_path(name)
    w, h = pin_dims(path)
    return img_tag(path, alt, w, h, cls, eager)


def product_dims(p):
    m = META.get('product:%s' % p['id'])
    if m:
        return m['w'], m['h']
    return 800, 1000


def badges_html(p):
    out = not is_in_stock(p)
    html = ''
    if out:
        html += '<span class="badge badge--out">ناموجود</span>'
    elif p['old'] > p['price']:
        html += '<span class="badge badge--sale">%s٪ تخفیف</span>' % fa(discount_pct(p))
    if not out and p['id'] in BEST_IDS:
        html += '<span class="badge badge--best">پرفروش</span>'
    if not out and p['id'] not in BEST_IDS and p['id'] in NEW_IDS:
        html += '<span class="badge badge--new">جدید</span>'
    return html


def price_html(p):
    if not is_in_stock(p):
        return '<span class="price-out">ناموجود</span>'
    html = '<span class="price">%s<small>تومان</small></span>' % fa_num(p['price'])
    if p['old'] > p['price']:
        html += '<span class="price-old">%s</span>' % fa_num(p['old'])
    return html


def product_card(p, eager=False):
    """Static product card, identical in structure to app.js cardHTML."""
    out = not is_in_stock(p)
    w, h = product_dims(p)
    colors = ''.join('<span class="color-dot" style="background:%s" title="%s"></span>' % (e(hexv), e(name))
                     for name, hexv in p['colors'][:4])
    more = '<span class="color-more">+%s</span>' % fa(len(p['colors']) - 4) if len(p['colors']) > 4 else ''
    href = url(product_route(p))
    img = img_tag(p['img_path'], '%s، %s نمد' % (p['name'], cat_name(p)), w, h, eager=eager)
    quick = ('<button class="quick-btn" type="button" data-quick-view="%d">%s<span>نمایش سریع</span></button>' % (
        p['id'], icon('eye')))
    if not out:
        quick += ('<button class="quick-btn quick-btn--icon" type="button" data-add-to-cart="%d" '
                  'aria-label="افزودن %s به سبد خرید">%s</button>' % (p['id'], e(p['name']), icon('bag')))
    return (
        '<article class="product-card{out}" data-id="{id}" data-cat="{cat}">'
        '<div class="product-card__media">'
        '<a href="{href}" aria-label="{name}">{img}</a>'
        '<div class="product-card__badges">{badges}</div>'
        '<button class="wish-btn" type="button" data-wishlist="{id}" aria-pressed="false" '
        'aria-label="افزودن {name} به علاقه‌مندی‌ها">{heart}</button>'
        '<div class="product-card__quick">{quick}</div>'
        '</div>'
        '<div class="product-card__body">'
        '<span class="product-card__cat">{catname}</span>'
        '<h3 class="product-card__title"><a href="{href}">{name}</a></h3>'
        '<div class="product-card__colors">{colors}{more}</div>'
        '<div class="product-card__foot">'
        '<div class="product-card__price">{price}</div>'
        '<button class="card-add" type="button" data-add-to-cart="{id}" aria-label="افزودن {name} به سبد خرید"{dis}>{addicon}</button>'
        '</div></div></article>'
    ).format(out=' is-out' if out else '', id=p['id'], cat=e(p['cat']), href=href, name=e(p['name']),
             img=img, badges=badges_html(p), heart=icon('heart'), quick=quick, catname=e(cat_name(p)),
             colors=colors, more=more, price=price_html(p), dis=' disabled' if out else '',
             addicon=icon('bag') if out else icon('plus'))


def post_card(post, with_cat_attr=False):
    href = url(post_route(post['slug']))
    w, h = pin_dims(post['cover'])
    cover = 'assets/images/pinterest/' + post['cover']
    return (
        '<article class="post-card"{dc}>'
        '<a class="post-card__cover" href="{href}" tabindex="-1" aria-hidden="true">'
        '{img}<span class="post-card__cat">{cat}</span></a>'
        '<div class="post-card__body">'
        '<div class="post-meta"><span>{date}</span><span class="dot"></span><span>{read}</span></div>'
        '<h3 class="post-card__title"><a href="{href}">{title}</a></h3>'
        '<p class="post-card__excerpt">{excerpt}</p>'
        '<div class="post-card__foot"><a class="link-more" href="{href}">خواندن مقاله{arrow}</a></div>'
        '</div></article>'
    ).format(dc=(' data-blog-cat="%s"' % e(post['cat'])) if with_cat_attr else '',
             href=href, img=img_tag(cover, post['title'], w, h), cat=e(post['cat']),
             date=e(post['date']), read=e(post['read']), title=e(post['title']),
             excerpt=e(post['excerpt']), arrow=arrow_left())


# ---------------------------------------------------------------------------
# document shell
# ---------------------------------------------------------------------------
def jsonld_scripts(blocks):
    out = []
    for b in blocks or []:
        if not b:
            continue
        out.append('<script type="application/ld+json">%s</script>' % json.dumps(
            b, ensure_ascii=False, separators=(',', ':')))
    return '\n'.join(out)


def head(title, desc, route, page, jsonld=None, og_image=OG_IMAGE, noindex=False,
         preload_image=None, body_class=''):
    canonical = abs_url(route)
    og = SITE + quote(og_image, safe='/')
    pre = ''
    if preload_image:
        pre = '\n<link rel="preload" as="image" href="%s" fetchpriority="high">' % asset(preload_image)
    robots = '<meta name="robots" content="noindex,follow">' if noindex else '<meta name="robots" content="index,follow">'
    fontfix = ('\n<script>if(location.protocol==="file:"){var l=document.createElement("link");l.rel="stylesheet";'
               'l.href="%s";document.head.appendChild(l)}</script>' % asset('assets/css/font-embed.css'))
    return (
        '<!DOCTYPE html>\n<html lang="fa-IR" dir="rtl" data-root="{root}">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>{title}</title>\n'
        '<meta name="description" content="{desc}">\n'
        '{robots}\n'
        '<link rel="canonical" href="{canonical}">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:site_name" content="نمد">\n'
        '<meta property="og:locale" content="fa_IR">\n'
        '<meta property="og:title" content="{title}">\n'
        '<meta property="og:description" content="{desc}">\n'
        '<meta property="og:url" content="{canonical}">\n'
        '<meta property="og:image" content="{og}">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:alt" content="نمد، دوخت تهران">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="{title}">\n'
        '<meta name="twitter:description" content="{desc}">\n'
        '<meta name="twitter:image" content="{og}">\n'
        '<meta name="theme-color" content="#021735">\n'
        '<link rel="icon" href="{favicon}" sizes="any">\n'
        '<link rel="icon" type="image/png" sizes="32x32" href="{fav32}">\n'
        '<link rel="apple-touch-icon" href="{fav32}">\n'
        '<link rel="preload" href="{font}" as="font" type="font/woff2" crossorigin>\n'
        '<link rel="stylesheet" href="{css}">{fontfix}{pre}\n'
        '{jsonld}\n'
        '</head>\n<body class="{body_class}" data-page="{page}">\n'
    ).format(root=prefix_for(route), title=e(title), desc=e(desc), robots=robots, canonical=canonical,
             og=e(og), favicon=asset('assets/images/brand/favicon.ico'),
             fav32=asset('assets/images/brand/favicon-32.png'),
             font=asset('assets/fonts/Vazirmatn-Variable.woff2'), css=asset('assets/css/styles.css'),
             pre=pre, fontfix=fontfix, jsonld=jsonld_scripts(jsonld), page=e(page), body_class=e(body_class))


def topbar():
    return (
        '<a class="skip-link" href="#main">رفتن به محتوای اصلی</a>\n'
        '<div class="topbar"><div class="container topbar__inner">'
        '<p class="topbar__note">%s<span>ارسال رایگان برای سفارش‌های بالای %s تومان</span></p>'
        '<span class="topbar__brand">کاوینیک، دوخت تهران</span>'
        '<div class="topbar__links">'
        '<a href="tel:+98215588747">پشتیبانی: %s</a>'
        '<a href="%s">راهنمای خرید</a>'
        '<a href="%s">خرید عمده</a>'
        '</div></div></div>'
    ) % (icon('truck'), fa_num(5000000), PHONES['support1'][0], url('guid'), url('BulkPurchase'))


def mega_panel():
    cats = []
    for i, c in enumerate(CATS):
        cats.append('<a href="%s"><span>%s <small>%s کالا</small></span>%s</a>' % (
            url('products/' + c['route'].strip('/').split('/')[-1]),
            e(c['name']), fa(cat_count(c['key'])), arrow_left()))
    feature = (
        '<a class="mega-feature" href="%s">%s<div class="mega-feature__body">'
        '<span>پیشنهاد ویژه نمد</span><h3>کت و شلوار مردانه الوانو</h3>'
        '<p>پارچه چهارفصل، دوخت صنعتی دقیق و فرمی که روی شانه می‌نشیند.</p>'
        '<span class="link-more">مشاهده کالکشن%s</span></div></a>'
    ) % (url('products/suits'), pin_img('p-013.webp', 'کت و شلوار مردانه نمد، نمای کالکشن'),
         arrow_left())
    quick = [
        ('products', 'همه محصولات'),
        ('products/kajoal', 'کژوال تابستانی'),
        ('products/مت-مردانه', 'ست‌های آماده'),
        ('products', 'همه محصولات'), ('products', 'فرو ویژه'), ('sets', 'ست‌های آماده'),
    ]
    quick_html = (
        '<a href="%s">%s همه محصولات</a>'
        '<a href="%s?sale=1">%s فروش ویژه</a>'
        '<a href="%s">%s راهنمای سایز</a>'
        '<a href="%s">%s خرید عمده</a>'
    ) % (url('products'), icon('grid', 'icon--sm'), url('products'), icon('star', 'icon--sm'),
         url('guid'), icon('ruler', 'icon--sm'), url('BulkPurchase'), icon('box', 'icon--sm'))
    return (
        '<div class="mega-panel" id="megaPanel" hidden><div class="mega-grid">'
        '<div><p class="mega-title">خرید بر اساس دسته‌بندی</p><div class="mega-cats">%s</div></div>'
        '%s</div>'
        '<div class="mega-foot"><div class="mega-quick">%s</div>'
        '<span class="mega-note">اگر در انتخاب سایز یا ست کردن تردید دارید، بخش مشاوره استایل در کنار شماست.</span></div>'
        '</div>'
    ) % (''.join(cats), feature, quick_html)


def header(active=''):
    def cur(route_key):
        return ' aria-current="page"' if active == route_key else ''
    nav = (
        '<li><a class="nav-link" href="%s"%s>خانه</a></li>'
        '<li class="mega-wrap"><button class="nav-link" id="megaToggle" type="button" aria-expanded="false" '
        'aria-controls="megaPanel">محصولات %s</button>%s</li>'
        '<li><a class="nav-link" href="%s"%s>کت و شلوار</a></li>'
        '<li><a class="nav-link" href="%s"%s>ست‌ها</a></li>'
        '<li><a class="nav-link" href="%s"%s>مجله</a></li>'
        '<li><a class="nav-link" href="%s"%s>درباره ما</a></li>'
        '<li><a class="nav-link nav-sale" href="%s"><span class="dot" aria-hidden="true"></span>فروش ویژه</a></li>'
    ) % (url(''), cur(''), icon('chevronDown'), mega_panel(), url('products/suits'), cur('products/suits'),
         url('products/مت-مردانه'), cur('products/مت-مردانه'), url('blogs'), cur('blogs'),
         url('about'), cur('about'), url('products', 'sale=1'))
    actions = (
        '<div class="header-actions">'
        '<button class="icon-btn header-search-btn search-head-btn" type="button" data-open-search aria-label="جستجو در محصولات">%s<span>جستجو</span></button>'
        '<a class="icon-btn wishlist-head-btn" href="%s" data-open-wishlist aria-label="علاقه‌مندی‌ها">%s<span class="count-badge" data-wishlist-count hidden>۰</span></a>'
        '<a class="icon-btn compare-head-btn" href="%s" aria-label="مقایسه محصولات">%s<span class="count-badge count-badge--gold" data-compare-count hidden>۰</span></a>'
        '<a class="icon-btn account-head-btn" href="%s" aria-label="حساب کاربری">%s</a>'
        '<span class="header-divider" aria-hidden="true"></span>'
        '<button class="icon-btn" type="button" data-open-cart aria-label="سبد خرید">%s<span class="count-badge" data-cart-count hidden>۰</span></button>'
        '</div>'
    ) % (icon('search'), url('profile/liked'), icon('heart'), url('compare'), icon('compare'),
         url('profile'), icon('user'), icon('bag'))
    return (
        '<header class="site-header" id="siteHeader"><div class="container header-inner">'
        '<button class="icon-btn nav-toggle" type="button" data-open-menu aria-label="باز کردن منو">%s</button>'
        '<a class="brand" href="%s"><img src="%s" alt="نمد" width="46" height="36" loading="eager"><span class="brand__tag">دوخت تهران<small>کاوینیک</small></span></a>'
        '<nav class="main-nav" aria-label="فهرست اصلی"><ul class="nav-list">%s</ul></nav>'
        '%s'
        '</div></header>'
    ) % (icon('grid'), url(''), asset('assets/images/brand/logo.png'), nav, actions)


def mobile_nav_drawer():
    links = (
        '<a href="%s">خانه%s</a><a href="%s">همه محصولات%s</a>'
        '<a href="%s?sale=1">فروش ویژه%s</a><a href="%s">مجله نمد%s</a>'
        '<a href="%s">درباره ما%s</a><a href="%s">ارتباط با ما%s</a><a href="%s">سوالات متداول%s</a>'
    ) % (url(''), arrow_left(), url('products'), arrow_left(), url('products'), arrow_left(),
         url('blogs'), arrow_left(), url('about'), arrow_left(), url('contact'), arrow_left(),
         url('faq'), arrow_left())
    cats = ''.join('<a href="%s"><span>%s</span>%s</a>' % (
        url('products/' + c['route'].strip('/').split('/')[-1]), e(c['name']), arrow_left()) for c in CATS)
    contact = (
        '<div class="mobile-nav-contact">'
        '<a href="tel:+98215588747">%s پشتیبانی: %s</a>'
        '<a href="tel:+989125551122">%s همراه و واتساپ: %s</a>'
        '<a href="%s">%s %s</a>'
        '</div>'
    ) % (icon('phone'), PHONES['support1'][0], icon('phone'), PHONES['mobile'][0],
         url('contact'), icon('pin'), e(ADDRESS))
    return (
        '<aside class="drawer drawer--right" id="mobileNav" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-label="منوی موبایل">'
        '<div class="drawer__head"><span class="drawer__title">منوی نمد</span>'
        '<button class="drawer__close" type="button" data-close-layer aria-label="بستن منو">%s</button></div>'
        '<div class="drawer__body"><nav class="mobile-nav-links" aria-label="پیوندهای موبایل">%s</nav>'
        '<p class="mega-title" style="margin-top:20px">دسته‌بندی‌ها</p><div class="mobile-cat-grid">%s</div>%s</div>'
        '</aside>'
    ) % (icon('close'), links, cats, contact)


def cart_drawer():
    return (
        '<aside class="drawer drawer--left" id="cartDrawer" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="cartDrawerTitle">'
        '<div class="drawer__head"><span class="drawer__title" id="cartDrawerTitle">سبد خرید <span class="count-pill" id="cartDrawerCount">۰ کالا</span></span>'
        '<button class="drawer__close" type="button" data-close-layer aria-label="بستن سبد خرید">%s</button></div>'
        '<div class="drawer__body" id="cartDrawerBody"></div>'
        '<div class="drawer__foot" id="cartDrawerFoot" hidden>'
        '<div class="summary-line summary-line--total"><span>جمع سبد خرید</span><strong id="cartDrawerSubtotal">۰ تومان</strong></div>'
        '<div class="drawer__cta"><a class="btn btn--primary" href="%s">مشاهده سبد و پرداخت</a>'
        '<a class="btn btn--outline" href="%s">ادامه خرید</a></div>'
        '<p class="drawer-note">%s هزینه ارسال در مرحله پرداخت و بر اساس روش انتخابی محاسبه می‌شود.</p>'
        '</div></aside>'
    ) % (icon('close'), url('basket'), url('products'), icon('truck'))


def wishlist_drawer():
    return (
        '<aside class="drawer drawer--right" id="wishlistDrawer" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="wishlistDrawerTitle">'
        '<div class="drawer__head"><span class="drawer__title" id="wishlistDrawerTitle">علاقه‌مندی‌ها <span class="count-pill" id="wishlistDrawerCount">۰ کالا</span></span>'
        '<button class="drawer__close" type="button" data-close-layer aria-label="بستن علاقه‌مندی‌ها">%s</button></div>'
        '<div class="drawer__body" id="wishlistDrawerBody"></div>'
        '<div class="drawer__foot"><div class="drawer__cta">'
        '<a class="btn btn--primary" href="%s">مشاهده <span data-wishlist-count-text>۰ کالا</span></a>'
        '<a class="btn btn--outline" href="%s">ادامه خرید</a></div></div></aside>'
    ) % (icon('close'), url('profile/liked'), url('products'))


def search_overlay():
    chips = ['پیراهن', 'کت و شلوار', 'شلوار جین', 'کفش', 'ست مردانه', 'پولیور']
    chip_html = ''.join('<button class="search-chip" type="button" data-search-chip="%s">%s</button>' % (e(c), e(c)) for c in chips)
    return (
        '<div class="search-overlay" id="searchOverlay" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-label="جستجو در محصولات">'
        '<div class="search-overlay__top"><div class="container search-overlay__bar">'
        '<form class="search-overlay__form" id="searchForm" role="search">%s'
        '<input class="search-overlay__input" id="searchInput" type="search" name="q" placeholder="نام محصول، دسته‌بندی یا کد را جستجو کنید" aria-label="عبارت جستجو" autocomplete="off" data-autofocus>'
        '</form>'
        '<button class="drawer__close" type="button" data-close-layer aria-label="بستن جستجو">%s</button>'
        '</div></div>'
        '<div class="container search-overlay__body">'
        '<p class="search-hint">%s جستجوهای پرتکرار:</p>'
        '<div class="search-chips">%s</div>'
        '<p class="search-hint" id="searchHint">نام محصول، دسته‌بندی یا کد محصول را بنویسید تا پیشنهادهای نمد را ببینید.</p>'
        '<div class="search-results" id="searchResults" aria-live="polite"></div>'
        '<a class="search-all" id="searchAll" href="%s"><span data-search-all-label>مشاهده همه محصولات</span>%s</a>'
        '</div></div>'
    ) % (icon('search'), icon('close'), icon('search'), chip_html, url('products'), arrow_left())


def quick_view_modal():
    return (
        '<div class="modal" id="quickView" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="quickViewTitle">'
        '<div class="modal__panel"><button class="modal__close" type="button" data-close-layer aria-label="بستن نمایش سریع">%s</button>'
        '<div id="quickViewContent"></div></div></div>'
    ) % icon('close')


def lightbox():
    return (
        '<div class="lightbox" id="lightbox" hidden aria-hidden="true" role="dialog" aria-modal="true" aria-label="نمایش بزرگ تصویر">'
        '<button class="lightbox__close" type="button" data-close-layer aria-label="بستن تصویر">%s</button>'
        '<button class="lightbox__nav lightbox__nav--prev" type="button" data-lb-prev aria-label="تصویر قبلی">%s</button>'
        '<button class="lightbox__nav lightbox__nav--next" type="button" data-lb-next aria-label="تصویر بعدی">%s</button>'
        '<figure class="lightbox__figure"><img id="lightboxImg" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==" alt="" width="900" height="1350">'
        '<figcaption class="lightbox__cap"><strong id="lightboxTitle"></strong><span id="lightboxMeta"></span></figcaption></figure>'
        '</div>'
    ) % (icon('close'), icon('arrowRight'), icon('arrowLeft'))


def footer_options():
    cards = [
        ('user', 'عضویت در نمد', 'با ساخت حساب کاربری، سفارش‌ها، علاقه‌مندی‌ها و امتیازهای خود را یکجا پیگیری کنید.', 'loginRegister', 'ورود و عضویت'),
        ('gift', 'خرید و هدایا', 'ست‌های آماده، کارت هدیه و بسته‌های پیشنهادی برای هدیه دادن به سلیقه‌های مختلف.', 'sets', 'دیدن ست‌ها و هدایا'),
        ('ruler', 'راهنمای خرید', 'انتخاب سایز، مراحل ثبت سفارش، شیوه‌های ارسال و پاسخ پرسش‌های پرتکرار.', 'guid', 'راهنمای خرید'),
        ('pin', 'فروشگاه‌ها', 'فروشگاه نمد در سهروردی تهران و امکان تحویل حضوری سفارش‌های اینترنتی.', 'contact', 'نشانی و ساعات کاری'),
    ]
    html = ''.join(
        '<a class="option-card" href="%s"><span class="option-card__icon">%s</span><h3>%s</h3><p>%s</p>'
        '<span class="link-more">%s%s</span></a>' % (url(r), icon(ic), e(t), e(p), e(l), arrow_left())
        for ic, t, p, r, l in cards)
    return '<section class="footer-options" aria-label="راه‌های ارتباط و خرید"><div class="container"><div class="footer-options__grid">%s</div></div></section>' % html


def footer():
    contact = (
        '<div class="footer-contact-line">%s<span>%s</span></div>'
        '<div class="footer-contact-line">%s<span><a href="tel:+98215588747">%s</a>، <a href="tel:+98215552214">%s</a></span></div>'
        '<div class="footer-contact-line">%s<span><a href="tel:+982191004606">%s</a> (فروش و عمده)</span></div>'
        '<div class="footer-contact-line">%s<span><a href="mailto:%s">%s</a></span></div>'
    ) % (icon('pin'), e(ADDRESS), icon('phone'), PHONES['support1'][0], PHONES['support2'][0],
         icon('phone'), PHONES['sales'][0], icon('mail'), EMAIL, EMAIL)
    socials = ''.join(
        '<a class="social-link" href="%s" target="_blank" rel="noopener noreferrer" aria-label="%s" title="%s">%s</a>' % (
            u, e(label), e(label), icon(ic)) for ic, label, u in SOCIALS)
    badges = (
        '<div class="footer-badges">'
        '<span class="footer-badge" title="نماد اعتماد الکترونیکی"><img src="%s" alt="نماد اعتماد الکترونیکی" width="86" height="94" loading="lazy"></span>'
        '<span class="footer-badge" title="اتحادیه کشوری کسب و کار مجازی"><img src="%s" alt="نشان اتحادیه کسب و کار مجازی" width="110" height="94" loading="lazy"></span>'
        '</div>'
    ) % (asset('assets/images/brand/enamad.webp'), asset('assets/images/brand/anjoman.webp'))
    quick = [
        ('about', 'درباره ما'), ('contact', 'ارتباط با ما'), ('faq', 'سوالات متداول'),
        ('blogs', 'مجله نمد'), ('blogs', 'مقالات'), ('returncondition', 'شرایط مرجوعی'),
        ('suggestions', 'انتقادات و پیشنهادات'),
    ]
    quick_html = ''.join('<a href="%s">%s</a>' % (url(r), e(t)) for r, t in quick)
    shop = [
        ('products', 'همه محصولات'), ('products', 'فرو ویژه'), ('sets', 'ست‌های آماده'),
        ('BulkPurchase', 'خرید عمده'), ('AfterSalesService', 'خدمات پس از فروش'), ('guid', 'راهنمای خرید'), ('compare', 'مقایسه محصولات'),
    ]
    shop_html = ''.join('<a href="%s">%s</a>' % (url('products', 'sale=1') if t == 'فرو ویژه' else url(r), e(t)) for r, t in shop)
    col_cats = [('kajoal', 'کژوال'), ('shirt', 'پیراهن'), ('jeans', 'شلوار جین'), ('suits', 'کت و شلوار مردانه'),
                ('مت-مردانه', 'ست‌های مردانه'), ('sweater', 'پولیور'), ('پیرهن-مردانه-رسمی', 'پیرهن رسمی')]
    cats_html = ''.join('<a href="%s">%s</a>' % (url('products/' + slug), e(label)) for slug, label in col_cats)
    return (
        '<footer class="site-footer"><div class="container">'
        '<div class="footer-grid">'
        '<div class="footer-brand"><img src="%s" alt="نمد، تولید کاوینیک" width="106" height="34" loading="lazy">'
        '<p>نمد برند پوشاک مردانه کاوینیک است؛ طراحی، برش و دوخت در کارگاه خودمان در تهران انجام می‌شود تا پوششی خوش‌دوخت، خوش‌قیمت و ماندگار داشته باشید.</p>'
        '%s<div class="footer-socials">%s</div>%s</div>'
        '<div class="footer-col"><h3>دسترسی سریع</h3><div class="footer-links footer-links--two">%s</div></div>'
        '<div class="footer-col"><h3>خرید از نمد</h3><div class="footer-links">%s</div></div>'
        '<div class="footer-col"><h3>دسته‌بندی‌ها</h3><div class="footer-links">%s</div></div>'
        '</div>'
        '<div class="footer-bottom"><span>© ۱۴۰۵ نمد، تولید کاوینیک. تمام حقوق محفوظ است.</span>'
        '<span><a href="%s">قوانین و مقررات</a> و <a href="%s">حریم خصوصی</a></span>'
        '<span class="footer-bottom__credit">طراحی و اجرا <strong><a href="https://bteamcooperation.ir/" target="_blank" rel="noopener">Bteam</a></strong></span></div>'
        '</div></footer>'
    ) % (asset('assets/images/brand/logo-white.webp'), contact, socials, badges, quick_html, shop_html,
         cats_html, url('terms'), url('terms'))


def mobile_bottom_nav(active=''):
    def cur(r):
        return ' aria-current="page"' if active == r else ''
    items = [
        ('', 'خانه', 'home', ''),
        ('basket', 'سبد خرید', 'bag', '<span class="count-badge" data-cart-count hidden>۰</span>'),
        ('products', 'محصولات', 'grid', ''),
        ('profile', 'پروفایل', 'user', ''),
    ]
    html = ''.join('<a href="%s"%s>%s<span>%s</span>%s</a>' % (
        url(r), cur(r), icon(ic), e(label), extra) for r, label, ic, extra in items)
    return '<nav class="mobile-bottom-nav" aria-label="دسترسی سریع موبایل"><div class="mobile-bottom-nav__grid">%s</div></nav>' % html


def overlay_misc():
    return (
        '<div class="page-overlay" id="pageOverlay" hidden></div>\n'
        '<div class="toast-wrap" id="toastWrap" aria-live="polite"></div>\n'
    )


def scripts():
    return ('<script src="%s" defer></script>\n<script src="%s" defer></script>\n' % (
        asset('assets/js/data.js'), asset('assets/js/app.js')))


def page_shell(route, *, page, title, desc, body, jsonld=None, og_image=OG_IMAGE, noindex=False,
               active='', preload_image=None, extra_head=''):
    """Wrap page body with the full chrome. `body` is markup that lives inside <main>."""
    CUR_FILE = out_file(route)
    global CUR
    old = CUR
    CUR = CUR_FILE
    try:
        top = head(title, desc, route, page, jsonld=jsonld, og_image=og_image, noindex=noindex,
                   preload_image=preload_image)
        chrome_top = top + topbar() + header(active)
        main = '<main id="main">\n' + body + '\n</main>\n'
        chrome_bottom = (
            footer_options() + footer() + mobile_bottom_nav(active) + mobile_nav_drawer() +
            cart_drawer() + wishlist_drawer() + search_overlay() + quick_view_modal() + lightbox() +
            overlay_misc() + scripts() + '</body>\n</html>\n'
        )
        html = chrome_top + main + chrome_bottom
        if extra_head:
            html = html.replace('</head>', extra_head + '\n</head>', 1)
        return html
    finally:
        CUR = old


# ---------------------------------------------------------------------------
# small section builders
# ---------------------------------------------------------------------------
def page_hero(title, lead, crumbs, meta=None, surface=True):
    meta_html = ''
    if meta:
        meta_html = '<div class="page-hero__meta">' + ''.join(
            '<span>%s%s</span>' % (icon(ic), e(t)) for ic, t in meta) + '</div>'
    return (
        '<section class="page-hero%s"><div class="container">%s<h1 class="page-hero__title">%s</h1>'
        '<p class="page-hero__lead">%s</p>%s</div></section>'
    ) % (' page-hero--surface' if surface else '', breadcrumbs(crumbs), e(title), e(lead), meta_html)


def section_head(eyebrow, title, lead='', link=None, center=False):
    link_html = link_more(link[0], link[1]) if link else ''
    center_cls = ' section-head--center' if center else ''
    lead_html = '<p class="section-lead">%s</p>' % lead if lead else ''
    return (
        '<div class="section-head%s"><div class="section-head__text"><span class="eyebrow">%s</span>'
        '<h2 class="section-title">%s</h2>%s</div>%s</div>'
    ) % (center_cls, e(eyebrow), title, lead_html, link_html)


def cta_band(title, text, actions):
    btns = ''.join('<a class="btn %s" href="%s">%s%s</a>' % (
        cls, url(r, q), e(label), arrow_left() if main else '') for r, q, label, cls, main in actions)
    return ('<section class="section section--tight"><div class="container"><div class="cta-band">'
            '<div><h2>%s</h2><p>%s</p></div><div class="cta-band__actions">%s</div></div></div></section>'
            ) % (e(title), e(text), btns)


def accordion_item(summary, body_html, open=False):
    return (
        '<details class="accordion-item"%s><summary><span>%s</span><span class="acc-icon">%s</span></summary>'
        '<div class="accordion-body">%s</div></details>'
    ) % (' open' if open else '', e(summary), icon('plus'), body_html)


def newsletter_block():
    return (
        '<section class="section section--tight" aria-labelledby="newsletterTitle"><div class="container">'
        '<div class="newsletter" data-form-scope><div class="newsletter__grid">'
        '<div><h2 id="newsletterTitle">نامه نمد را از دست ندهید</h2>'
        '<p>هر دو هفته یک ایمیل کوتاه درباره کالکشن‌های تازه، راهنمای استایل و تخفیف‌های ویژه مشترکان.</p></div>'
        '<div><form class="newsletter__form" id="newsletterForm" novalidate>'
        '<label class="sr-only" for="newsletterEmail">نشانی ایمیل</label>'
        '<input id="newsletterEmail" type="email" name="email" placeholder="نشانی ایمیل شما" required autocomplete="email">'
        '<button class="btn btn--gold" type="submit">عضویت در خبرنامه</button></form>'
        '<div class="newsletter__success" data-form-success hidden>%s<span>عضویت شما ثبت شد. اولین شماره نامه نمد به‌زودی برایتان ارسال می‌شود.</span></div>'
        '<p class="newsletter__note">%s فقط ایمیل‌های مرتبط با نمد را می‌فرستیم. هر زمان بخواهید می‌توانید لغو عضویت کنید.</p></div>'
        '</div></div></div></section>'
    ) % (icon('check'), icon('lock'))


def form_success(msg='درخواست شما با موفقیت ثبت شد. کارشناسان نمد به‌زودی با شما تماس می‌گیرند.'):
    return '<div class="form-success" data-form-success hidden role="status">%s<span>%s</span></div>' % (icon('check'), e(msg))


def demo_banner(text):
    return '<p class="demo-banner">%s<span>%s</span></p>' % (icon('info'), e(text))
