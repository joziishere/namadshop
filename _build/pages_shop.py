# -*- coding: utf-8 -*-
"""Shop listing, category pages, product pages, basket, checkout and compare."""
from kit import *  # noqa

EN = {c: str(i) for i, c in enumerate(FA_DIGITS)}


def en_digits(s):
    return ''.join(EN.get(ch, ch) for ch in str(s))


def size_key(s):
    letters = {'S': 0, 'M': 1, 'L': 2, 'XL': 3, 'XXL': 4, '3XL': 5}
    if s in letters:
        return (0, letters[s])
    n = en_digits(s)
    return (1, int(n)) if n.isdigit() else (2, 0)


def all_sizes():
    seen = []
    for p in PRODUCTS:
        for s in p['sizes']:
            if s not in seen:
                seen.append(s)
    return sorted(seen, key=size_key)


def all_colors():
    seen = []
    for p in PRODUCTS:
        for name, hexv in p['colors']:
            if name not in [x[0] for x in seen]:
                seen.append((name, hexv))
    return seen


def crumbs_ld(items):
    return {
        '@context': 'https://schema.org', '@type': 'BreadcrumbList',
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': name,
             'item': SITE if not route else abs_url(route)}
            for i, (name, route) in enumerate(items)
        ],
    }


def filter_group(title, inner, icon_name=None):
    ic = icon(icon_name) if icon_name else ''
    return '<div class="filter-group"><div class="filter-group__title"><span>%s</span>%s</div>%s</div>' % (
        e(title), ic, inner)


def color_and_size_filters():
    colors = all_colors()
    color_html = '<div class="color-filter">' + ''.join(
        '<label class="color-check"><input type="checkbox" name="color" value="%s">'
        '<span class="color-dot" style="background:%s"></span><span>%s</span></label>' % (
            e(name), e(hexv), e(name)) for name, hexv in colors) + '</div>'
    sizes = all_sizes()
    size_html = '<div class="filter-list" style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px 6px">' + ''.join(
        '<label class="filter-check"><input type="checkbox" name="size" value="%s"><span>%s</span></label>' % (
            e(s), e(s)) for s in sizes) + '</div>'
    return (
        '<div class="filter-group"><div class="filter-group__title"><span>رنگ</span>%s</div>%s</div>' % (
            icon('grid'), color_html) +
        filter_group('سایز', size_html, 'ruler')
    )


def price_and_stock_filters():
    return (
        filter_group('محدوده قیمت (تومان)',
                     '<div class="price-range"><input class="input" id="priceMin" type="text" inputmode="numeric" '
                     'placeholder="از" aria-label="حداقل قیمت به تومان"><span>تا</span>'
                     '<input class="input" id="priceMax" type="text" inputmode="numeric" placeholder="تا" '
                     'aria-label="حداکثر قیمت به تومان"></div>'
                     '<div class="filter-actions"><button class="btn btn--outline" type="button" data-apply-price>اعمال قیمت</button>'
                     '<button class="btn btn--ghost" type="button" data-clear-filters>پاک کردن</button></div>', 'wallet') +
        filter_group('موجودی', '<label class="filter-check"><input type="checkbox" id="onlyStock">'
                               '<span>فقط کالاهای موجود</span></label>', 'check')
    )


def cat_filters():
    return filter_group('دسته‌بندی', '<div class="filter-list">' + ''.join(
        '<label class="filter-check"><input type="checkbox" name="cat" value="%s"><span>%s</span>'
        '<span class="count">%s</span></label>' % (e(c['key']), e(c['name']), fa(cat_count(c['key'])))
        for c in CATS) + '</div>', 'filter')


def shop_toolbar():
    sorts = [('default', 'پیشنهاد نمد'), ('best', 'پرفروش‌ترین'), ('new', 'جدیدترین'),
             ('cheap', 'ارزان‌ترین'), ('expensive', 'گران‌ترین'), ('discount', 'بیشترین تخفیف')]
    return (
        '<div class="shop-toolbar"><div class="shop-toolbar__left">'
        '<span class="shop-count" data-shop-count aria-live="polite">در حال آماده‌سازی محصولات...</span>'
        '<div class="shop-search">%s<label class="sr-only" for="shopSearch">جستجو در محصولات</label>'
        '<input class="input" id="shopSearch" type="search" placeholder="جستجو در محصولات..." autocomplete="off"></div>'
        '</div><div class="shop-toolbar__right">'
        '<label class="shop-sort">مرتب‌سازی:<span class="sr-only">ترتیب نمایش محصولات</span>'
        '<select class="select" id="shopSort">%s</select></label>'
        '<button class="btn btn--outline btn--sm filter-toggle" type="button" data-open-filters>%s فیلترها</button>'
        '</div></div>'
    ) % (icon('search'), ''.join('<option value="%s">%s</option>' % (v, e(l)) for v, l in sorts), icon('filter'))


def shop_grid(cards, mode, cats=''):
    return (
        '<div class="active-filters" data-active-filters></div>'
        '<div class="product-grid" data-shop-grid data-shop-mode="%s"%s>%s</div>'
        '<div class="load-more-wrap"><button class="btn btn--outline btn--lg" type="button" data-load-more>نمایش محصولات بیشتر</button></div>'
    ) % (mode, (' data-shop-cats="%s"' % e(cats)) if cats else '', ''.join(product_cards(cards)))


def product_cards(cards):
    return [product_card(p) for p in cards]


# ---------------------------------------------------------------------------
def products_page():
    sidebar = (
        '<aside class="shop-sidebar" id="shopSidebar" aria-label="فیلترهای محصولات">'
        '<div class="shop-sidebar__head"><span>فیلترها</span>'
        '<button class="drawer__close" type="button" data-close-filters aria-label="بستن فیلترها">%s</button></div>'
        '%s%s%s</aside>'
    ) % (icon('close'), cat_filters(), color_and_size_filters(), price_and_stock_filters())
    body = page_hero(
        'همه محصولات نمد',
        'کالکشن کامل پوشاک مردانه و زنانه نمد: کت‌وشلوار، پیراهن، ست‌های روزمره، شلوار جین و کتان، کفش و بافت. '
        'با فیلترهای رنگ، سایز و قیمت، گزینه مناسب خود را پیدا کنید.',
        [('خانه', ''), ('محصولات', None)],
        meta=[('grid', '۲۹ محصول'), ('shield', 'ضمانت اصالت کاوینیک'), ('refresh', '۷ روز مهلت تعویض')])
    body += (
        '<section class="section--tight shop-top"><div class="container"><div class="shop-layout">%s'
        '<div>%s%s</div></div>'
        '<div class="filter-overlay" id="filterOverlay" hidden></div></div></section>'
    ) % (sidebar, shop_toolbar(), shop_grid(PRODUCTS, 'all'))
    body += cta_band(
        'در انتخاب سایز یا ست کردن تردید دارید؟',
        'کارشناسان استایل نمد در انتخاب سایز، رنگ و ست کردن لباس کنار شما هستند؛ مشاوره رایگان است.',
        [('consultation', '', 'درخواست مشاوره استایل', 'btn btn--gold', True),
         ('guid', '', 'راهنمای سایز', 'btn btn--ghost-light', False)])
    itemlist = {
        '@context': 'https://schema.org', '@type': 'ItemList', 'name': 'همه محصولات نمد',
        'numberOfItems': len(PRODUCTS),
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'url': abs_url(product_route(p)), 'name': p['name']}
            for i, p in enumerate(PRODUCTS)],
    }
    return dict(route='products', page='products', active='products',
                title='فروشگاه لباس مردانه و زنانه | همه محصولات نمد',
                desc='خرید آنلاین همه محصولات نمد: کت‌وشلوار مردانه و زنانه، پیراهن، ست روزمره، شلوار جین و کتان، کفش و پولیور با دوخت کاوینیک تهران، ارسال سریع و ۷ روز ضمانت تعویض.',
                body=body, jsonld=[itemlist, crumbs_ld([('خانه', ''), ('محصولات', 'products')])])


def category_page(cp):
    slug = cp['slug']
    match = cp['match']
    cards = [p for p in PRODUCTS if p['cat'] in match]
    route = 'products/' + slug
    cover = cp['covers'][0]
    w, h = pin_dims('assets/images/pinterest/' + cover)
    hero = (
        '<div class="container"><section class="cat-hero" aria-label="%s">'
        '<img class="cat-hero__img" src="%s" alt="%s، %s نمد" width="%d" height="%d" loading="eager" fetchpriority="high" decoding="async">'
        '<div class="cat-hero__body">%s<h1>%s</h1><p>%s</p>'
        '<div class="cat-hero__meta"><span>%s %s محصول</span><span>%s ضمانت اصالت کاوینیک</span>'
        '<span>%s تعویض تا ۷ روز</span></div></div></section></div>'
    ) % (e(cp['h1']), asset('assets/images/pinterest/' + cover), e(cp['h1']), e(cp['title']), w, h,
         breadcrumbs([('خانه', ''), ('محصولات', 'products'), (cp['title'], None)]),
         e(cp['h1']), e(cp['intro']), icon('grid'), fa(len(cards)), icon('shield'), icon('refresh'))
    sidebar = (
        '<aside class="shop-sidebar" id="shopSidebar" aria-label="فیلترهای محصولات">'
        '<div class="shop-sidebar__head"><span>فیلترها</span>'
        '<button class="drawer__close" type="button" data-close-filters aria-label="بستن فیلترها">%s</button></div>'
        '%s%s</aside>'
    ) % (icon('close'), color_and_size_filters(), price_and_stock_filters())
    related_cats = [c for c in CAT_PAGES if c['slug'] != slug][:6]
    note = (
        '<section class="section section--tight"><div class="container"><div class="content-card">'
        '<span class="eyebrow">نکته استایل نمد</span><h2 class="section-title" style="font-size:clamp(1.3rem,2.2vw,1.7rem)">%s</h2>'
        '<p class="mt-16">%s</p>'
        '<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap">%s</div></div></div></section>'
    ) % (e('پیشنهاد ما برای تکمیل استایل'), e(cp['note']), ''.join(
        '<a class="btn btn--outline btn--sm" href="%s">%s</a>' % (url('products/' + c['slug']), e(c['h1']))
        for c in related_cats))
    body = hero + (
        '<section class="section--tight shop-top"><div class="container"><div class="shop-layout">%s'
        '<div>%s%s</div></div>'
        '<div class="filter-overlay" id="filterOverlay" hidden></div></div></section>'
    ) % (sidebar, shop_toolbar(), shop_grid(cards, 'match', ','.join(match))) + note
    body += cta_band('این کالکشن را کامل‌تر ببینید',
                     'برای دیدن همه محصولات نمد، پیشنهادهای فروش ویژه و ست‌های آماده سری بزنید.',
                     [('products', '', 'همه محصولات', 'btn btn--gold', True),
                      ('products/مت-مردانه', '', 'ست‌های آماده', 'btn btn--ghost-light', False)])
    itemlist = {
        '@context': 'https://schema.org', '@type': 'ItemList', 'name': cp['h1'],
        'numberOfItems': len(cards),
        'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'url': abs_url(product_route(p)), 'name': p['name']}
            for i, p in enumerate(cards)],
    }
    return dict(route=route, page='category', active='products',
                title='%s | نمد' % cp['title'],
                desc='%s در نمد؛ %s خرید آنلاین با دوخت کاوینیک، ارسال سریع، ضمانت اصالت و ۷ روز مهلت تعویض.' % (
                    cp['h1'], cp['intro']),
                body=body, jsonld=[itemlist, crumbs_ld([('خانه', ''), ('محصولات', 'products'), (cp['title'], route)])])


def product_page(p):
    route = product_route(p)
    out = not is_in_stock(p)
    cat = CAT_BY_KEY[p['cat']]
    cat_slug = cat['route'].strip('/').split('/')[-1]
    pct = discount_pct(p)
    w, h = product_dims(p)
    img_rel = p['img_path']
    sizes = p['sizes']
    first_size = next((s for s in sizes if s not in p['sold']), '')
    colors = p['colors']
    first_color = colors[0][0] if colors else ''
    # gallery
    badges = badges_html(p)
    thumbs = [
        (img_rel, '%s، %s نمد' % (p['name'], cat['name']), 'تصویر محصول', True),
    ]
    for i, lk in enumerate(p.get('look') or []):
        lp = pin_path(lk)
        lw, lh = pin_dims(lp)
        thumbs.append((lp, 'ایده استایل با %s، تصویر %s' % (p['name'], fa(i + 1)),
                       'پیشنهاد استایل %s' % fa(i + 1), False))
    thumbs_html = ''.join(
        '<button class="gallery-thumb" type="button" data-gallery-thumb data-src="%s" data-alt="%s" '
        'data-caption="%s" aria-pressed="%s" aria-label="نمایش %s">%s</button>' % (
            asset(src), e(alt), e(cap), 'true' if first else 'false', e(cap),
            img_tag(src, alt, *(product_dims(p) if src == img_rel else pin_dims(src))))
        for src, alt, cap, first in thumbs)
    gallery = (
        '<div class="product-gallery"><div class="gallery-main" id="galleryMain">'
        '<img id="galleryMainImg" src="%s" alt="%s، %s نمد" width="%d" height="%d" loading="eager" fetchpriority="high" decoding="async">'
        '<div class="gallery-main__badges">%s</div>'
        '<button class="gallery-zoom-btn" id="zoomBtn" type="button" aria-pressed="false">%s<span>بزرگ‌نمایی تصویر</span></button>'
        '<span class="gallery-caption" id="galleryCaption">تصویر محصول</span></div>'
        '<div class="gallery-thumbs">%s</div></div>'
    ) % (asset(img_rel), e(p['name']), e(cat['name']), w, h, badges or '', icon('zoom'), thumbs_html)

    price_html_p = ''
    if out:
        price_html_p = '<div class="product-price"><span class="price-out" style="font-size:1.3rem">ناموجود</span></div>'
    else:
        price_html_p = (
            '<div class="product-price"><span class="product-price__now">%s<small>تومان</small></span>%s%s</div>'
        ) % (fa_num(p['price']),
             ('<span class="product-price__old">%s تومان</span>' % fa_num(p['old'])) if p['old'] > p['price'] else '',
             ('<span class="product-price__save">%s٪ تخفیف</span>' % fa(pct)) if pct else '')
    swatches = ''.join(
        '<button class="swatch" type="button" data-color="%s" style="background:%s" aria-pressed="%s" '
        'aria-label="رنگ %s" title="%s"></button>' % (
            e(name), e(hexv), 'true' if name == first_color else 'false', e(name), e(name))
        for name, hexv in colors)
    size_btns = ''.join(
        '<button class="size-option" type="button" data-size="%s" aria-pressed="%s"%s title="%s">%s</button>' % (
            e(s), 'true' if (s == first_size and not out) else 'false',
            ' disabled' if (s in p['sold'] or out) else '',
            'ناموجود' if s in p['sold'] else e(s), e(s))
        for s in sizes)
    info = (
        '<div class="product-info">'
        '<a class="product-info__cat" href="%s">%s<span>%s</span></a>'
        '<h1 class="product-info__title">%s</h1>'
        '<div class="product-info__meta"><span>%s کد محصول: %s</span>'
        '<span class="stock-chip%s">%s</span><span>%s %s</span></div>'
        '<p class="product-info__short">%s</p>'
        '<div class="product-info__price">%s'
        '<button class="buy-icon-btn" type="button" data-wishlist="%s" aria-pressed="false" aria-label="افزودن %s به علاقه‌مندی‌ها">%s</button></div>'
        '<p class="product-info__installment">%s</p>'
        '<div class="product-options">'
        '<div class="option-group"><div class="option-group__head"><label>رنگ</label><span data-selected-color>%s</span></div>'
        '<div class="swatches">%s</div></div>'
        '<div class="option-group"><div class="option-group__head"><label>سایز</label><span data-selected-size>%s</span></div>'
        '<div class="size-options">%s</div>'
        '<p class="kicker-note">برای انتخاب دقیق سایز، <a href="%s" style="color:var(--green);font-weight:700">راهنمای سایز نمد</a> را ببینید.</p></div>'
        '<p class="option-error" id="optionError" role="alert"></p></div>'
        '<div class="product-buy">'
        '<div class="qty qty--lg" data-product-qty><button type="button" data-product-dec aria-label="کاهش تعداد">%s</button>'
        '<output aria-label="تعداد">۱</output><button type="button" data-product-inc aria-label="افزایش تعداد">%s</button></div>'
        '<button class="btn btn--primary btn--lg" type="button" data-product-add%s>%s<span>%s</span></button>'
        '<button class="buy-icon-btn" type="button" data-compare="%s" aria-pressed="false" aria-label="افزودن %s به مقایسه">%s</button>'
        '</div>'
        '<div class="product-text-links">'
        '<button type="button" data-demo-toast="این محصول در کالکشن حضوری فروشگاه سهروردی نیز موجود است.">%s استعلام موجودی حضوری</button>'
        '<button type="button" data-demo-toast="ارسال رایگان سفارش‌های بالای ۵٬۰۰۰٬۰۰۰ تومان است.">%s شرایط ارسال</button>'
        '<a href="%s" style="display:inline-flex;align-items:center;gap:6px;font-size:.8rem;font-weight:600;color:var(--green)">%s مشاوره استایل</a>'
        '</div>'
        '<div class="product-perks">'
        '<div class="product-perk">%s<div><strong>ارسال سریع</strong>تهران همان روز، شهرها ۲ تا ۴ روز کاری</div></div>'
        '<div class="product-perk">%s<div><strong>ضمانت اصالت</strong>تولید کاوینیک با کارت گارانتی</div></div>'
        '<div class="product-perk">%s<div><strong>تعویض سایز</strong>تا ۷ روز پس از تحویل</div></div>'
        '</div></div>'
    ) % (url('products/' + cat_slug), arrow_left(), e(cat['name']), e(p['name']),
         icon('grid', 'icon--sm'), fa_num(p['id']), ' stock-chip--out' if out else '',
         'ناموجود' if out else 'موجود در انبار', icon('box', 'icon--sm'), e(cat['name']),
         e(p['short']), price_html_p, p['id'], e(p['name']), icon('heart'),
         'قیمت‌ها شفاف و نهایی است؛ هزینه ارسال در مرحله پرداخت بر اساس روش انتخابی محاسبه می‌شود.',
         e(first_color), swatches, e(first_size if not out else 'ناموجود'), size_btns, url('guid'),
         icon('minus'), icon('plus'), ' disabled' if out else '', icon('bag'),
         'ناموجود' if out else 'افزودن به سبد خرید', p['id'], e(p['name']), icon('compare'),
         icon('pin', 'icon--sm'), icon('truck', 'icon--sm'), url('consultation'), icon('user', 'icon--sm'),
         icon('truck'), icon('shield'), icon('refresh'))

    long_paras = ''.join('<p>%s</p>' % e(t) for t in p['long'])
    specs = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), e(v)) for k, v in p['specs'])
    specs += '<div><dt>کد محصول</dt><dd>%s</dd></div><div><dt>دسته‌بندی</dt><dd>%s</dd></div>' % (
        fa_num(p['id']), e(cat['name']))
    specs += '<div><dt>سایزها</dt><dd>%s</dd></div><div><dt>رنگ‌ها</dt><dd>%s</dd></div>' % (
        e('، '.join(sizes)), e('، '.join([c[0] for c in colors])))
    acc = (
        '<div class="product-accordion">' +
        accordion_item('توضیحات کامل محصول', long_paras + '<p>%s</p>' % e(p['short']), open=True) +
        accordion_item('مشخصات فنی', '<dl class="spec-list">%s</dl>' % specs) +
        accordion_item('ارسال و تحویل',
                       '<ul><li>ارسال با پیک تهران برای سفارش‌های ثبت‌شده تا ساعت ۱۴ همان روز.</li>'
                       '<li>ارسال با پست پیشتاز به سراسر ایران، ۲ تا ۴ روز کاری.</li>'
                       '<li>هزینه ارسال در مرحله پرداخت و بر اساس روش انتخابی محاسبه می‌شود.</li>'
                       '<li>ارسال سفارش‌های بالای ۵٬۰۰۰٬۰۰۰ تومان رایگان است.</li></ul>') +
        accordion_item('شرایط مرجوعی و تعویض',
                       '<p>تا ۷ روز پس از تحویل، در صورت نداشتن اثر استفاده و سالم بودن برچسب، امکان تعویض سایز یا رنگ وجود دارد. '
                       'برای توضیحات کامل به صفحه <a href="%s" style="color:var(--green);font-weight:700">شرایط مرجوعی</a> مراجعه کنید.</p>' % url('returncondition')) +
        '</div>'
    )

    # related products
    rel = [x for x in PRODUCTS if x['cat'] == p['cat'] and x['id'] != p['id']]
    for x in PRODUCTS:
        if len(rel) >= 4:
            break
        if x['id'] != p['id'] and x not in rel and is_in_stock(x):
            rel.append(x)
    related = (
        '<section class="section section--tight related-section" aria-labelledby="relTitle"><div class="container">%s'
        '<div class="product-grid">%s</div></div></section>'
    ) % (section_head('شاید بپسندید', 'محصولات <span>مرتبط</span>', '', ('products', 'همه محصولات')),
         ''.join(product_card(x) for x in rel[:4]))

    crumbs = [('خانه', ''), ('محصولات', 'products'), (cat['name'], 'products/' + cat_slug), (p['name'], None)]
    body = (
        '<div class="product-page"><div class="container" data-product="%d" data-id="%d">%s'
        '<div class="product-layout">%s%s</div></div></div>%s'
    ) % (p['id'], p['id'], breadcrumbs(crumbs), gallery, info + acc, related)

    offer = {
        '@type': 'Offer', 'url': abs_url(route), 'priceCurrency': 'IRT', 'price': p['price'],
        'availability': 'https://schema.org/OutOfStock' if out else 'https://schema.org/InStock',
        'itemCondition': 'https://schema.org/NewCondition', 'priceValidUntil': '2027-03-20',
        'seller': {'@type': 'Organization', 'name': 'نمد'},
    }
    product_ld = {
        '@context': 'https://schema.org', '@type': 'Product', 'name': p['name'],
        'sku': str(p['id']), 'mpn': str(p['id']), 'description': p['short'],
        'image': [SITE + quote(img_rel, safe='/')],
        'brand': {'@type': 'Brand', 'name': 'نمد'},
        'manufacturer': {'@type': 'Organization', 'name': 'کاوینیک'},
        'category': cat['name'],
        'color': '، '.join([c[0] for c in colors]),
        'offers': offer,
    }
    return dict(route=route, page='product', active='product',
                title=('%s | نمد' % p['name']) if p['name'] != 'پیرهن و شلوار' else ('پیرهن و شلوار کد %s | نمد' % p_code(p)),
                desc=('%s؛ %s خرید آنلاین از نمد با ضمانت اصالت کاوینیک، ارسال سریع و ۷ روز مهلت تعویض.' % (
                    p['name'], p['short']))[:300],
                body=body, jsonld=[product_ld, crumbs_ld(crumbs)], og_image=img_rel)


def basket_page():
    body = page_hero('سبد خرید', 'کالاهای انتخابی خود را بازبینی کنید، تعداد را تغییر دهید و برای تکمیل سفارش به مرحله پرداخت بروید.',
                     [('خانه', ''), ('سبد خرید', None)],
                     meta=[('shield', 'پرداخت امن بانکی'), ('truck', 'ارسال رایگان بالای ۵ میلیون تومان')])
    body += (
        '<div class="cart-page"><div class="container"><div id="cartPageContent">'
        '<div class="cart-empty"><h2>سبد خرید شما</h2><p>برای مشاهده کالاهای سبد خرید، جاوااسکریپت مرورگر باید فعال باشد.</p>'
        '<a class="btn btn--primary" href="%s">مشاهده محصولات</a></div></div></div></div>'
    ) % url('products')
    return dict(route='basket', page='basket', active='basket', title='سبد خرید | نمد',
                desc='سبد خرید آنلاین نمد؛ کالاهای انتخابی خود را بازبینی کنید و سفارش را با ارسال سریع و پرداخت امن نهایی کنید.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('سبد خرید', 'basket')])], noindex=True)


def invoice_page():
    ship = [
        ('post', 'پست پیشتاز', '۴۵۰٬۰۰۰ تومان', '۲ تا ۴ روز کاری، ارسال به سراسر ایران', True),
        ('courier', 'پیک تهران', '۷۵۰٬۰۰۰ تومان', 'تحویل همان روز برای سفارش‌های ثبت‌شده تا ساعت ۱۴ در تهران', False),
        ('pickup', 'تحویل حضوری', 'رایگان', 'از فروشگاه نمد، سهروردی، کوچه فرهاد، پلاک ۴', False),
    ]
    ship_html = ''.join(
        '<label class="ship-option"><input type="radio" name="shipping" value="%s"%s>'
        '<span class="ship-option__body"><span class="ship-option__top">%s<span>%s</span></span><p>%s</p></span></label>' % (
            v, ' checked' if chk else '', e(t), e(price), e(desc)) for v, t, price, desc, chk in ship)
    pays = [
        ('online', 'درگاه اینترنتی بانکی', 'پرداخت اینترنتی', 'انتقال به درگاه امن بانکی (نمایشی)', True),
        ('cod', 'پرداخت در محل', 'پرداخت در محل', 'فقط برای ارسال با پیک تهران یا تحویل حضوری', False),
    ]
    pay_html = ''.join(
        '<label class="ship-option"><input type="radio" name="payment" value="%s" data-label="%s"%s>'
        '<span class="ship-option__body"><span class="ship-option__top">%s</span><p>%s</p></span></label>' % (
            v, e(lbl), ' checked' if chk else '', e(t), e(desc)) for v, lbl, t, desc, chk in pays)

    main_form = (
        '<form id="checkoutForm" class="checkout-main" novalidate>'
        '<div class="form-card"><div class="form-card__head"><span class="form-card__num">۱</span><h2>اطلاعات گیرنده</h2></div>'
        '<div class="form-grid">'
        '<div class="field"><label for="ckName">نام و نام خانوادگی <span class="req">*</span></label>'
        '<input class="input" id="ckName" name="name" type="text" required autocomplete="name" placeholder="مثلاً آرمان رضایی">'
        '<span class="field-error" data-error-for="ckName"></span></div>'
        '<div class="field"><label for="ckPhone">شماره موبایل <span class="req">*</span></label>'
        '<input class="input phone-input" id="ckPhone" name="phone" type="tel" inputmode="numeric" required autocomplete="tel" placeholder="۰۹۱۲۵۵۵۱۱۲۲" dir="ltr">'
        '<span class="field-hint">کد پیگیری سفارش به این شماره پیامک می‌شود.</span></div>'
        '<div class="field"><label for="ckCity">استان و شهر <span class="req">*</span></label>'
        '<input class="input" id="ckCity" name="city" type="text" required autocomplete="address-level2" placeholder="مثلاً تهران"></div>'
        '<div class="field"><label for="ckPostal">کد پستی</label>'
        '<input class="input" id="ckPostal" name="postal" type="text" inputmode="numeric" autocomplete="postal-code" placeholder="۱۰ رقم" dir="ltr"></div>'
        '<div class="field field--full"><label for="ckAddress">نشانی کامل پستی <span class="req">*</span></label>'
        '<textarea class="textarea" id="ckAddress" name="address" rows="3" required autocomplete="street-address" placeholder="خیابان، کوچه، پلاک، واحد"></textarea></div>'
        '<div class="field field--full"><label for="ckNote">یادداشت برای ارسال</label>'
        '<textarea class="textarea" id="ckNote" name="note" rows="2" placeholder="مثلاً بسته را عصر تحویل دهید (اختیاری)"></textarea></div>'
        '</div></div>'
        '<div class="form-card"><div class="form-card__head"><span class="form-card__num">۲</span><h2>روش ارسال</h2></div>'
        '<div class="ship-options">%s</div></div>'
        '<div class="form-card"><div class="form-card__head"><span class="form-card__num">۳</span><h2>روش پرداخت</h2></div>'
        '<div class="pay-options">%s</div>'
        '<label class="check mt-16"><input type="checkbox" id="ckTerms" name="terms" required>'
        '<span>قوانین و مقررات فروش نمد را خوانده‌ام و <a href="%s" style="color:var(--green);font-weight:700">می‌پذیرم</a>.</span></label>'
        '</div>'
        '<button class="btn btn--primary btn--lg btn--block" type="submit">%s ثبت و پرداخت سفارش</button>'
        '%s'
        '</form>'
    ) % (ship_html, pay_html, url('terms'), icon('lock'), demo_banner(
        'این فروشگاه یک نسخه نمایشی است؛ پرداخت واقعی انجام نمی‌شود و سفارش‌ها در جایی ذخیره نمی‌شوند.'))
    aside = (
        '<aside class="cart-summary checkout-summary" aria-label="خلاصه سفارش"><h2>خلاصه سفارش</h2>'
        '<div class="checkout-items" id="checkoutItems"></div>'
        '<div id="checkoutSummaryLines"></div>'
        '<label for="couponInput" style="display:block;font-size:.82rem;font-weight:700;margin-top:8px">کد تخفیف</label>'
        '<div class="coupon-row"><input class="input" id="couponInput" type="text" placeholder="مثلاً NAMAD10" autocomplete="off" dir="ltr">'
        '<button class="btn btn--outline" type="button" data-apply-coupon>اعمال</button>'
        '<button class="btn btn--ghost" type="button" data-remove-coupon hidden>حذف</button></div>'
        '<p class="coupon-msg" id="couponMsg" aria-live="polite"></p>'
        '<div class="cart-summary__coupon-hint">کدهای نمایشی: <strong dir="ltr">NAMAD10</strong> برای ۱۰٪ تخفیف تا سقف ۳٬۰۰۰٬۰۰۰ تومان و '
        '<strong dir="ltr">TEHRAN</strong> برای ارسال رایگان.</div>'
        '<p class="kicker-note" id="shipFreeHint" aria-live="polite"></p>'
        '<div class="cart-summary__secure">%s پرداخت امن از طریق درگاه بانکی</div>'
        '<p class="mt-16" style="font-size:.8rem"><a class="link-more" href="%s">بازگشت به سبد خرید</a></p>'
        '</aside>'
    ) % (icon('shield'), url('basket'))
    area = '<div id="checkoutArea" class="checkout-layout" hidden>%s%s</div>' % (main_form, aside)
    success = (
        '<div class="order-success" id="orderSuccess" hidden tabindex="-1">'
        '<span class="order-success__icon">%s</span><h2>سفارش شما با موفقیت ثبت شد</h2>'
        '<p>از خرید شما سپاسگزاریم. جزئیات سفارش به شماره موبایل واردشده پیامک می‌شود (در نسخه نمایشی پیامکی ارسال نمی‌شود).</p>'
        '<div class="order-code">کد پیگیری سفارش: <span data-order-code>در حال ثبت</span></div>'
        '<p data-order-detail></p>'
        '<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center">'
        '<a class="btn btn--primary" href="%s">بازگشت به فروشگاه</a>'
        '<a class="btn btn--outline" href="%s">پیگیری سفارش‌ها</a>'
        '<a class="btn btn--outline" href="%s">مشاهده محصولات</a></div></div>'
    ) % (icon('check'), url(''), url('profile/accountorder'), url('products'))
    body = page_hero('تسویه حساب و ثبت سفارش',
                     'اطلاعات گیرنده، روش ارسال و پرداخت را مشخص کنید. هزینه ارسال و کد تخفیف به‌صورت زنده در خلاصه سفارش اعمال می‌شود.',
                     [('خانه', ''), ('سبد خرید', 'basket'), ('تسویه حساب', None)],
                     meta=[('shield', 'پرداخت امن'), ('truck', 'ارسال سریع'), ('refresh', '۷ روز تعویض')])
    body += '<div class="cart-page"><div class="container">%s%s</div></div>' % (area, success)
    return dict(route='basket/invoice', page='invoice', active='basket', title='تسویه حساب و پرداخت | نمد',
                desc='تکمیل خرید از فروشگاه نمد: اطلاعات گیرنده، انتخاب روش ارسال و پرداخت، اعمال کد تخفیف و ثبت سفارش.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('سبد خرید', 'basket'), ('تسویه حساب', 'basket/invoice')])], noindex=True)


def compare_page():
    body = page_hero('مقایسه محصولات',
                     'حداکثر چهار محصول را از نظر قیمت، جنس، سایز، رنگ و موجودی کنار هم بسنجید تا انتخاب راحت‌تری داشته باشید.',
                     [('خانه', ''), ('مقایسه محصولات', None)],
                     meta=[('compare', 'مقایسه تا ۴ محصول'), ('star', 'مشخص شدن بهترین قیمت و محبوبیت')])
    body += (
        '<div class="cart-page"><div class="container">'
        '<div style="display:flex;justify-content:flex-end;margin-bottom:6px">'
        '<button class="btn btn--outline btn--sm" type="button" data-compare-clear hidden>%s پاک کردن فهرست مقایسه</button></div>'
        '<div id="compareArea"><div class="cart-empty"><h2>فهرست مقایسه</h2>'
        '<p>برای مشاهده جدول مقایسه، جاوااسکریپت مرورگر باید فعال باشد.</p>'
        '<a class="btn btn--primary" href="%s">مشاهده محصولات</a></div></div></div></div>'
    ) % (icon('trash'), url('products'))
    return dict(route='compare', page='compare', active='', title='مقایسه محصولات | نمد',
                desc='مقایسه محصولات نمد از نظر قیمت، جنس، سایز، رنگ، موجودی و محبوبیت؛ حداکثر چهار محصول را کنار هم بسنجید.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('مقایسه محصولات', 'compare')])], noindex=True)
