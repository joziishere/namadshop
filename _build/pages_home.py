# -*- coding: utf-8 -*-
"""Home page."""
from kit import *  # noqa


def cat_card(num, title, sub, route, img, feature=False, query=''):
    return (
        '<a class="cat-card%s" href="%s">%s<span class="cat-card__num">%s</span>'
        '<div class="cat-card__body"><div><span class="cat-card__title">%s</span>'
        '<span class="cat-card__sub">%s</span></div><span class="cat-card__arrow">%s</span></div></a>'
    ) % (' cat-card--feature' if feature else '', url(route, query),
         pin_img(img, title + ' نمد'), fa(num), e(title), e(sub), arrow_left())


def home_page():
    route = ''
    active = ''
    # --- hero ---
    slides = [
        ('hero-01.webp', '', 'کالکشن پاییز و زمستان ۱۴۰۵', 'پوششی که <em>تهران</em> را می‌شناسد',
         'نمد، برند پوشاک مردانه کاوینیک است. از کت‌وشلوار رسمی تا ست‌های روزمره، همه‌چیز در کارگاه خودمان در تهران طراحی، برش و دوخت می‌شود.',
         [('products', '', 'مشاهده محصولات', 'btn btn--gold btn--lg'),
          ('about', '', 'داستان نمد', 'btn btn--ghost-light btn--lg')],
         [('shield', 'دوخت کاوینیک'), ('truck', 'ارسال از تهران'), ('refresh', '۷ روز ضمانت تعویض')]),
        ('hero-02.webp', ' hero-slide--02', 'فروش ویژه پایان فصل', 'تا <em>۳۰٪</em> تخفیف روی کالکشن منتخب',
         'پیراهن، کت‌وشلوار و ست‌های محبوب با تخفیف واقعی تا پایان موجودی. پیش از تمام‌شدن سایزها انتخاب کنید.',
         [('products', 'sale=1', 'دیدن تخفیف‌ها', 'btn btn--gold btn--lg'),
          ('products/kajoal', '', 'کژوال تابستانی', 'btn btn--ghost-light btn--lg')],
         [('star', 'تخفیف روی ۷ محصول منتخب'), ('truck', 'ارسال رایگان بالای ۵ میلیون تومان'), ('lock', 'پرداخت امن بانکی')]),
        ('hero-03.webp', ' hero-slide--03', 'ست‌های آماده نمد', 'یک انتخاب، <span class="mint">استایل کامل</span>',
         'ست کردن لباس وقت زیادی می‌گیرد. ما ست‌های هماهنگ آماده کرده‌ایم تا با یک انتخاب، از روی شانه تا نوک کفش هماهنگ باشید.',
         [('products/مت-مردانه', '', 'مشاهده ست‌ها', 'btn btn--gold btn--lg'),
          ('consultation', '', 'مشاوره استایل', 'btn btn--ghost-light btn--lg')],
         [('grid', 'ست‌های ۲ تا ۳ تکه'), ('check', 'هماهنگی رنگ و پارچه'), ('ruler', 'راهنمای سایز رایگان')]),
    ]
    slides_html = []
    for i, (img, cls, kicker, title, text, actions, meta) in enumerate(slides):
        acts = ''.join('<a class="%s" href="%s">%s</a>' % (acls, url(r, q), e(lbl)) for r, q, lbl, acls in actions)
        metas = '<span class="dot" aria-hidden="true"></span>'.join(
            '<span>%s%s</span>' % (icon(ic, 'icon--sm'), e(t)) for ic, t in meta)
        slides_html.append(
            '<div class="hero-slide%s%s" aria-hidden="%s">%s'
            '<div class="container hero__inner"><div class="hero__content">'
            '<span class="hero__kicker">%s</span><%s class="hero__title">%s</%s>'
            '<p class="hero__text">%s</p><div class="hero__actions">%s</div>'
            '<div class="hero__meta">%s</div></div></div></div>'
            % (cls, ' is-active' if i == 0 else '', 'false' if i == 0 else 'true',
               img_tag('assets/images/pinterest/' + img, 'کالکشن پوشاک مردانه نمد، ' + kicker, 1600, 900,
                       'hero-slide__img', eager=(i == 0)),
               e(kicker), 'h1' if i == 0 else 'h2', title, 'h1' if i == 0 else 'h2', e(text), acts, metas))
    hero = (
        '<section class="hero" data-hero aria-label="پیشنهادهای ویژه نمد">%s'
        '<div class="hero__controls">'
        '<button class="hero-arrow" type="button" data-hero-prev aria-label="اسلاید قبلی">%s</button>'
        '<button class="hero-arrow" type="button" data-hero-next aria-label="اسلاید بعدی">%s</button>'
        '<span class="hero-counter"><span data-hero-current>۰۱</span> / ۰۳</span>'
        '<div class="hero-progress" role="tablist" aria-label="انتخاب اسلاید">'
        '<button type="button" class="is-active" data-hero-go aria-label="اسلاید ۱" aria-current="true"></button>'
        '<button type="button" data-hero-go aria-label="اسلاید ۲"></button>'
        '<button type="button" data-hero-go aria-label="اسلاید ۳"></button></div></div>'
        '<div class="hero-badge"><span class="hero-badge__seal">نمد</span>'
        '<div>کارگاه کاوینیک، تهران<small>طراحی و تولید پوشاک مردانه</small></div></div>'
        '</section>'
    ) % (''.join(slides_html), arrow_right(), arrow_left())

    # --- trust ---
    trust_items = [
        ('truck', 'ارسال سریع و مطمئن', 'تهران همان روز با پیک، سایر شهرها ۲ تا ۴ روز کاری با پست پیشتاز.'),
        ('shield', 'ضمانت اصالت کالا', 'هر محصول نمد در کارگاه کاوینیک تولید و با کارت گارانتی ارسال می‌شود.'),
        ('refresh', '۷ روز ضمانت تعویض', 'اگر سایز یا رنگ مناسبتان نبود، تا هفت روز امکان تعویض دارید.'),
        ('ruler', 'مشاوره انتخاب سایز', 'راهنمای سایز دقیق و مشاوره رایگان برای انتخاب کت‌وشلوار و ست.'),
    ]
    trust = '<section class="trust-strip" aria-label="مزیت‌های خرید از نمد"><div class="container"><div class="trust-grid">%s</div></div></section>' % ''.join(
        '<div class="trust-item"><span class="trust-item__icon">%s</span><div><h3>%s</h3><p>%s</p></div></div>' % (
            icon(ic), e(t), e(p)) for ic, t, p in trust_items)

    # --- categories mosaic ---
    mosaic = (
        cat_card(1, 'کت و شلوار مردانه', 'کت‌وشلوار مجلسی و کاری با دوخت الوانو', 'products/suits', 'p-013.webp', feature=True) +
        cat_card(2, 'کژوال مردانه', 'پیراهن و پوشش روزمره تابستانی', 'products/kajoal', 'p-007.webp') +
        cat_card(3, 'پیراهن مردانه', 'پولوشرت، تیشرت و پیراهن نیم‌زیپ', 'products/shirt', 'p-009.webp') +
        cat_card(4, 'ست‌های مردانه', 'ست‌های هماهنگ پیراهن و شلوار', 'products/مت-مردانه', 'p-015.webp') +
        cat_card(5, 'شلوار جین و کتان', 'رگولار، کتان و لینن مردانه', 'products/jeans', 'p-011.webp') +
        cat_card(6, 'کفش روزمره', 'کفش‌های سفید و راحت مردانه', 'products/shoes', 'p-021.webp') +
        cat_card(7, 'پولیور و بافت', 'پولیور گرم پاییز و زمستان', 'products/sweater', 'p-019.webp') +
        cat_card(8, 'سویشرت و هودی', 'هودی کلاه‌دار و راحتی روزمره', 'products/sweatshirt', 'p-017.webp')
    )
    cats_section = (
        '<section class="section section--surface" aria-labelledby="catsTitle"><div class="container">%s'
        '<div class="cat-mosaic">%s</div></div></section>'
    ) % (section_head('دسته‌بندی‌ها', 'از کمد روزمره تا <span>مراسم مهم</span>',
                      'دسته‌بندی مورد نظرتان را انتخاب کنید یا از میان ۲۹ محصول فعال نمد بگردید.',
                      ('products', 'همه محصولات')), mosaic)

    # --- bestsellers ---
    best = [P_BY_ID[i] for i in (35, 58, 37, 49)]
    best_section = (
        '<section class="section section--paper" aria-labelledby="bestTitle"><div class="container">%s'
        '<div class="product-grid">%s</div></div></section>'
    ) % (section_head('پرفروش‌ترین‌ها', 'انتخاب‌های محبوب <span>مشتریان نمد</span>',
                      'محصولاتی که بیشترین سفارش و رضایت را داشته‌اند؛ از کت‌وشلوار الوانو تا پیراهن راه‌راه تابستانی.',
                      ('products', 'مشاهده همه محصولات')),
         ''.join(product_card(p) for p in best))

    # --- sale ---
    sale = [P_BY_ID[i] for i in (58, 47, 37, 28)]
    perks = [
        ('truck', 'ارسال رایگان سفارش‌های بالای ۵ میلیون تومان'),
        ('refresh', '۷ روز مهلت تعویض سایز'),
        ('lock', 'پرداخت امن از درگاه بانکی'),
    ]
    cd_boxes = [('d', 'روز'), ('h', 'ساعت'), ('m', 'دقیقه'), ('s', 'ثانیه')]
    cd_html = '<span class="countdown__sep" aria-hidden="true">:</span>'.join(
        '<div class="countdown__box"><strong data-cd-%s>۰۰</strong><span>%s</span></div>' % (k, lbl)
        for k, lbl in cd_boxes)
    sale_section = (
        '<section class="section section--navy sale-section" aria-labelledby="saleTitle"><div class="container">'
        '<div class="sale-head"><div class="sale-head__title"><span class="eyebrow">فرصت محدود</span>'
        '<h2 class="section-title" id="saleTitle">فروش ویژه <span class="gold">پایان فصل</span></h2></div>'
        '<div class="countdown-wrap"><span class="countdown-label">پایان فروش ویژه تا</span>'
        '<div class="countdown" data-countdown data-days="2" data-hours="8" role="timer" aria-label="زمان باقی‌مانده فروش ویژه">%s</div></div>'
        '<div>%s</div></div>'
        '<div class="product-grid">%s</div>'
        '<div class="sale-perks">%s</div></div></section>'
    ) % (cd_html, link_more('products', 'همه تخفیف‌ها', query='sale=1'),
         ''.join(product_card(p) for p in sale),
         ''.join('<span class="sale-perk">%s%s</span>' % (icon(ic), e(t)) for ic, t in perks))

    # --- sets ---
    set_rows = [P_BY_ID[i] for i in (28, 63, 62)]
    rows_html = ''.join(
        '<a class="set-row" href="%s"><span class="set-row__num">%s</span>'
        '<span class="set-row__img">%s</span><span class="set-row__name">%s<span class="set-row__meta">%s</span></span>'
        '<span class="set-row__price">%s%s</span></a>' % (
            url(product_route(p)), fa(i + 1), img_tag(p['img_path'], p['name'], 72, 84),
            e(p['name']), e(cat_name(p)), toman(p['price']),
            ('<del>%s</del>' % fa_num(p['old'])) if p['old'] > p['price'] else '')
        for i, p in enumerate(set_rows))
    sets_section = (
        '<section class="section sets-section" aria-labelledby="setsTitle"><div class="container"><div class="sets-layout">'
        '<div class="sets-media">%s%s<div class="sets-seal"><strong>۲ تکه</strong><span>پیراهن و شلوار هماهنگ</span></div></div>'
        '<div><span class="eyebrow">ست‌های آماده</span>'
        '<h2 class="section-title" id="setsTitle">یک انتخاب، <span>استایل کامل</span></h2>'
        '<p class="section-lead">وقتی رنگ و پارچه پیراهن و شلوار از قبل با هم هماهنگ باشند، انتخاب کردن ساده‌تر و نتیجه مطمئن‌تر است. '
        'ست‌های نمد را برای مهمانی، محل کار و روزهای تعطیل آماده کرده‌ایم.</p>'
        '<div class="sets-list">%s</div>'
        '<div class="mt-24" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn--primary" href="%s">مشاهده همه ست‌ها%s</a>'
        '<a class="btn btn--outline" href="%s">پیرهن و شلوار</a></div></div>'
        '</div></div></section>'
    ) % ('<div class="sets-media__main">' + pin_img('p-016.webp', 'ست مردانه نمد، پیراهن و شلوار هماهنگ') + '</div>',
         '<div class="sets-media__mini">' + pin_img('p-054.webp', 'جزئیات دوخت ست مردانه نمد') + '</div>',
         rows_html, url('products/مت-مردانه'), arrow_left(), url('products/پیرهن-شلوار'))

    # --- catalog ---
    cat_points = [
        '۲۹ محصول فعال در ۱۱ دسته‌بندی',
        'کت‌وشلوار، ست، پیراهن، شلوار، کفش و بافت',
        'تخفیف پلکانی برای سفارش‌های عمده از ۱۰ عدد',
        'ارسال به سراسر ایران با پست پیشتاز و پیک تهران',
        'امکان همکاری با فروشگاه‌ها، مزون‌ها و سفارش‌های سازمانی',
        'پشتیبانی اختصاصی و مشاوره انتخاب سایز',
    ]
    catalog_section = (
        '<section class="section section--navy" aria-labelledby="catalogTitle"><div class="container"><div class="catalog-layout">'
        '<div class="catalog-media">%s<div class="catalog-badge"><strong>کالکشن ۱۴۰۵</strong><span>۲۹ محصول، ۱۱ دسته‌بندی</span></div></div>'
        '<div><span class="eyebrow">کالکشن کامل</span>'
        '<h2 class="section-title" id="catalogTitle">کالکشن کامل نمد، <span>یک جا</span></h2>'
        '<p class="section-lead">می‌خواهید همه محصولات را یک‌بار مرور کنید یا برای فروشگاه خود سفارش عمده بدهید؟ '
        'کالکشن کامل نمد و شرایط خرید عمده را یکجا ببینید.</p>'
        '<ul class="catalog-list">%s</ul>'
        '<div class="mt-24" style="display:flex;gap:12px;flex-wrap:wrap"><a class="btn btn--gold" href="%s">مشاهده آنلاین کالکشن%s</a>'
        '<a class="btn btn--ghost-light" href="%s">درخواست خرید عمده</a></div></div>'
        '</div></div></section>'
    ) % (pin_img('p-061.webp', 'کالکشن پوشاک مردانه نمد', 'catalog-media__img'),
         ''.join('<li>%s<span>%s</span></li>' % (icon('check'), e(t)) for t in cat_points),
         url('products'), arrow_left(), url('BulkPurchase'))

    # --- story ---
    story_section = (
        '<section class="section section--paper" aria-labelledby="storyTitle"><div class="container"><div class="story-layout">'
        '<div class="story-media">%s<div class="story-media__frame"></div>'
        '<div class="story-media__tag"><strong>کاوینیک</strong><span>طراحی، برش و دوخت در تهران</span></div></div>'
        '<div><span class="eyebrow">درباره نمد</span>'
        '<h2 class="section-title" id="storyTitle">از کارگاه کاوینیک تا <span>کمد شما</span></h2>'
        '<p class="lead">نمد نام تجاری کاوینیک است؛ مجموعه‌ای که کار خود را با یک کارگاه کوچک دوخت در تهران آغاز کرد و '
        'امروز پوشاک مردانه را از طراحی و الگوسازی تا کنترل کیفیت نهایی، زیر یک سقف تولید می‌کند.</p>'
        '<p>به همین دلیل است که می‌توانیم درباره پارچه، فرم یقه، جای دکمه‌ها و کیفیت دوخت با اطمینان حرف بزنیم. '
        'هر محصول پیش از بسته‌بندی از نظر دوخت، اتوکشی و سالم بودن دکمه‌ها بازبینی می‌شود.</p>'
        '<div class="story-stats">'
        '<div class="story-stat"><strong>۱۱</strong><span>دسته‌بندی محصول</span></div>'
        '<div class="story-stat"><strong>۲۹</strong><span>محصول فعال در کالکشن</span></div>'
        '<div class="story-stat"><strong>۷ روز</strong><span>مهلت تعویض سایز</span></div></div>'
        '<div style="display:flex;align-items:center;gap:20px;flex-wrap:wrap"><a class="btn btn--primary" href="%s">داستان ما%s</a>'
        '<div class="signature">%s<span>نمد، تولید کاوینیک</span></div></div></div>'
        '</div></div></section>'
    ) % ('<div class="story-media__main">' + pin_img('p-030.webp', 'کارگاه دوخت و پارچه‌های نمد') + '</div>',
         url('about'), arrow_left(), img_tag('assets/images/brand/logo-1.png', 'نشان نمد', 566, 179, 'signature__img'))

    # --- magazine ---
    mag_posts = [POST_BY_SLUG['test'], POST_BY_SLUG['xdf'], POST_BY_SLUG['مهم-بود-تیشرت-راه-راه']]
    mag_section = (
        '<section class="section section--surface" aria-labelledby="magTitle"><div class="container">%s'
        '<div class="blog-grid">%s</div></div></section>'
    ) % (section_head('مجله نمد', 'راهنمای <span>استایل مردانه</span>',
                      'مقاله‌هایی درباره انتخاب کت‌وشلوار، ست کردن رنگ‌ها و نگهداری لباس.',
                      ('blogs', 'همه مقالات')), ''.join(post_card(p) for p in mag_posts))

    body = hero + trust + cats_section + best_section + sale_section + sets_section + catalog_section + story_section + mag_section + newsletter_block()

    org = {
        '@context': 'https://schema.org',
        '@type': ['Organization', 'ClothingStore'],
        '@id': SITE + '#organization',
        'name': 'نمد',
        'alternateName': 'کاوینیک',
        'slogan': 'دوخت تهران',
        'url': SITE,
        'logo': SITE + 'assets/images/brand/logo.png',
        'image': SITE + OG_IMAGE,
        'description': 'نمد، برند پوشاک مردانه کاوینیک؛ طراحی و تولید کت‌وشلوار، پیراهن، شلوار و ست‌های مردانه در تهران.',
        'telephone': '+98215588747',
        'email': EMAIL,
        'priceRange': '$$',
        'address': {'@type': 'PostalAddress', 'streetAddress': 'کوچه فرهاد، پلاک ۴', 'addressLocality': 'تهران',
                    'addressRegion': 'تهران', 'addressCountry': 'IR'},
        'geo': {'@type': 'GeoCoordinates', 'latitude': 35.7658757, 'longitude': 51.4798689},
        'openingHoursSpecification': [{'@type': 'OpeningHoursSpecification',
                                       'dayOfWeek': ['Saturday', 'Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday'],
                                       'opens': '10:00', 'closes': '20:00'}],
        'sameAs': [s[2] for s in SOCIALS],
    }
    site = {
        '@context': 'https://schema.org', '@type': 'WebSite', '@id': SITE + '#website', 'name': 'نمد',
        'url': SITE, 'inLanguage': 'fa-IR', 'publisher': {'@id': SITE + '#organization'},
        'potentialAction': {'@type': 'SearchAction',
                            'target': {'@type': 'EntryPoint', 'urlTemplate': SITE + 'products/?q={search_term_string}'},
                            'query-input': 'required name=search_term_string'},
    }
    itemlist = {
        '@context': 'https://schema.org', '@type': 'ItemList', 'name': 'پرفروش‌ترین‌های نمد',
        'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': abs_url(product_route(p)), 'name': p['name']}
                            for i, p in enumerate(best)],
    }
    return dict(route=route, page='home', active=active,
                title='فروشگاه لباس | نمد',
                desc='نمد، برند پوشاک مردانه کاوینیک با دوخت تهران؛ خرید کت‌وشلوار، پیراهن، شلوار و ست‌های مردانه با ارسال سریع، ۷ روز ضمانت تعویض و مشاوره رایگان سایز.',
                body=body, jsonld=[org, site, itemlist],
                preload_image='assets/images/pinterest/hero-01.webp')
