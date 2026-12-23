# -*- coding: utf-8 -*-
"""Brand, gallery, news, services, sets, profile shells and 404."""
from kit import *  # noqa
from pages_shop import crumbs_ld, product_cards
from pages_info import section, value_card, prose, media_frame


def _dash(s):
    return e(s)


# ---------------------------------------------------------------------------
# brand
# ---------------------------------------------------------------------------
def brand_page():
    route = 'brand'
    looks = [
        ('p-045.webp', 'کژوال شهری', 'ست روزمره مردانه', 'ترکیب پیراهن تابستونی راه‌راه با شلوار کتان کرم؛ انتخابی سبک برای روزهای گرم و پیاده‌روی‌های عصرگاهی.'),
        ('p-046.webp', 'اداری و رسمی', 'کت‌وشلوار الوانو', 'کت‌وشلوار دبل‌برست سرمه‌ای با پیراهن روشن؛ ترکیبی کلاسیک برای جلسه‌های کاری و مراسم رسمی.'),
        ('p-047.webp', 'زمستانی', 'پولیور و شلوار پارچه‌ای', 'پولیور خاکستری روی پیراهن یقه‌دار با شلوار پارچه‌ای سرمه‌ای؛ لایه‌ای گرم و مرتب برای روزهای سرد.'),
        ('p-048.webp', 'نیمه‌رسمی', 'کت تک و شلوار لینن', 'کت تک سرمه‌ای و شلوار لینن روشن؛ برای مهمانی‌هایی که می‌خواهید رسمی به نظر برسید، بدون کراوات.'),
        ('p-049.webp', 'ورزشی و راحت', 'هودی و سویشرت', 'هودی کلاه‌دار کرم با شلوار جین رگولار؛ استایل راحت آخر هفته که با کتانی سفید کامل می‌شود.'),
        ('p-050.webp', 'مجلسی', 'ست پیرهن و شلوار', 'ست هماهنگ پیرهن و شلوار با رنگ‌بندی تیره؛ انتخابی آماده برای مراسم‌ها که ست کردن را ساده می‌کند.'),
    ]
    looks_html = ''.join(
        '<article class="look-card">%s<div class="look-card__body"><span>%s</span><h3>%s</h3><p>%s</p></div></article>' % (
            pin_img(img, 'ایده استایل %s با پوشاک نمد' % tag, eager=(i == 0)), e(tag), e(title), e(desc))
        for i, (img, tag, title, desc) in enumerate(looks))
    body = (
        '<section class="section section--paper" style="padding-bottom:40px"><div class="container"><div class="brand-hero">'
        '<div><span class="eyebrow">برند نمد</span>'
        '<h1 class="section-title" style="margin-top:10px">پوششی که <span>تهران</span> را می‌شناسد</h1>'
        '<p class="section-lead">نمد، برند پوشاک مردانه کاوینیک است؛ ساخته‌شده برای مردی که سادگی را دوست دارد، '
        'به جزئیات اهمیت می‌دهد و دنبال لباسی است که سال‌ها همراه او بماند.</p>'
        '<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap">'
        '<a class="btn btn--primary" href="%s">مشاهده محصولات%s</a>'
        '<a class="btn btn--outline" href="%s">مجموعه ال‌سی من (LC MAN)</a></div>'
        '<div class="brand-logo-box mt-32"><img src="%s" alt="لوگوی برند نمد" width="132" height="48" loading="lazy">'
        '<span>نمد؛ دوخت تهران، از سال‌های دور تا امروز</span></div></div>'
        '<div class="brand-hero__media">%s</div></div></div></section>'
    ) % (url('products'), arrow_left(), url('brand/lcman'), asset('assets/images/brand/logo.png'),
         pin_img('p-044.webp', 'نمایی از استایل مردانه با پوشاک برند نمد', eager=True))
    body += section(
        section_head('هویت بصری', 'چه چیزی نمد را <span>متمایز می‌کند؟</span>') +
        '<div class="value-grid value-grid--4">' +
        value_card('scissors', 'طراحی ساده و ماندگار', 'از طرح‌های شلوغ و زودگذر فاصله می‌گیریم؛ رنگ‌های آرام و خط‌های تمیز، امضای نمد است.') +
        value_card('shield', 'پارچه‌های کاربردی', 'پارچه‌ها را بر اساس فصل، فرم بدن و دوام انتخاب می‌کنیم؛ نه فقط بر اساس ظاهر در عکس.') +
        value_card('ruler', 'فیت درست', 'الگوها با تمرکز بر فیت مردانه ایرانی طراحی می‌شوند تا لباس از همان اولین پوشیدن، درست بنشیند.') +
        value_card('heart', 'قیمت منصفانه', 'چون خودمان تولید می‌کنیم، می‌توانیم کیفیت بالا را با قیمت واقعی و بدون واسطه به شما برسانیم.') +
        '</div>', cls='section--surface', label='هویت برند نمد')
    body += section(
        section_head('لوک‌بوک', 'استایل‌هایی با <span>پوشاک نمد</span>', 'شش ایده برای ترکیب متفاوت محصولات؛ برای خرید هر استایل روی کالکشن مربوطه بزنید.',
                     link=('products', 'خرید کالکشن')) +
        '<div class="look-grid">%s</div>' % looks_html, cls='')
    body += cta_band('برند نمد را روی تن خودتان امتحان کنید',
                     'کالکشن کامل محصولات را ببینید یا با کارشناسان ما برای انتخاب استایل مشورت کنید.',
                     [('products', '', 'مشاهده محصولات', 'btn btn--gold', True),
                      ('brand/lcman', '', 'آشنایی با ال‌سی من', 'btn btn--ghost-light', False)])
    return dict(route=route, page='brand', active='', title='برند نمد | هویت، لوک‌بوک و داستان برند',
                desc='برند نمد، پوشاک مردانه کاوینیک؛ طراحی ساده و ماندگار، پارچه‌های کاربردی، فیت درست و قیمت منصفانه. لوک‌بوک استایل‌های نمد را ببینید.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('برند نمد', route)])])


def lcman_page():
    route = 'brand/lcman'
    looks = [
        ('p-051.webp', 'روزمره', 'تیشرت و شلوار کتان', 'تیشرت ساده با شلوار کتان کمرکش؛ راحت، خنک و مناسب پیاده‌روی‌های روزانه.'),
        ('p-052.webp', 'جوان‌پسند', 'سویشرت و جین', 'سویشرت نیم‌زیپ با شلوار جین رگولار؛ برای دانشگاه، دورهمی و سفرهای کوتاه.'),
        ('p-053.webp', 'اسپرت شهری', 'هودی و کتانی', 'هودی کلاه‌دار با کفش روزمره سفید؛ استایل اسپرت شهری برای آخر هفته.'),
    ]
    looks_html = ''.join(
        '<article class="look-card">%s<div class="look-card__body"><span>%s</span><h3>%s</h3><p>%s</p></div></article>' % (
            pin_img(img, 'استایل ال‌سی من، %s' % title), e(tag), e(title), e(desc))
        for img, tag, title, desc in looks)
    body = (
        '<section class="section section--paper" style="padding-bottom:40px"><div class="container"><div class="brand-hero">'
        '<div><span class="eyebrow">زیرمجموعه نمد</span>'
        '<h1 class="section-title" style="margin-top:10px">ال‌سی من؛ <span>LC MAN</span></h1>'
        '<p class="section-lead">ال‌سی من خط جوان‌تر و راحت‌تر نمد است؛ کالکشنی برای روزمره‌ها، '
        'از دانشگاه و دورهمی تا سفر و آخر هفته. همان دوخت تهران، این بار با حال‌وهوایی کژوال.</p>'
        '<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap">'
        '<a class="btn btn--primary" href="%s">دیدن محصولات کژوال%s</a>'
        '<a class="btn btn--outline" href="%s">بازگشت به برند نمد</a></div></div>'
        '<div class="brand-hero__media">%s</div></div></div></section>'
    ) % (url('products/kajoal'), arrow_left(), url('brand'), pin_img('p-054.webp', 'استایل جوان و روزمره ال‌سی من از نمد', eager=True))
    body += section(
        section_head('ویژگی‌های ال‌سی من', 'ساده، راحت، <span>همه‌روزه</span>') +
        '<div class="value-grid">' +
        value_card('grid', 'فیت آزادتر', 'برش‌های راحت‌تر و کمی آزادتر برای حرکت روزانه؛ بدون آنکه بی‌فرم به نظر برسد.') +
        value_card('refresh', 'پارچه‌های سبک', 'کتان، لینن، جین و دورس‌های نرم؛ پارچه‌هایی که در روزهای شلوغ راحت‌تان می‌کنند.') +
        value_card('star', 'رنگ‌های تازه', 'در کنار سرمه‌ای و مشکی همیشگی، رنگ‌های روشن مثل کرم، سبز و آبی هم در ال‌سی من جا دارند.') +
        '</div>', cls='section--surface')
    body += section(
        section_head('استایل‌های ال‌سی من', 'سه ایده برای <span>روزمره‌ها</span>', link=('products/kajoal', 'خرید کالکشن کژوال')) +
        '<div class="look-grid">%s</div>' % looks_html, cls='')
    body += cta_band('ال‌سی من را در کالکشن کژوال ببینید',
                     'پیراهن‌های تابستونی، ست‌های روزمره، شلوار جین و کفش‌های راحت در یک صفحه.',
                     [('products/kajoal', '', 'مشاهده کالکشن کژوال', 'btn btn--gold', True),
                      ('products', '', 'همه محصولات', 'btn btn--ghost-light', False)])
    return dict(route=route, page='brand', active='', title='ال‌سی من LC MAN | زیرمجموعه کژوال نمد',
                desc='ال‌سی من (LC MAN) خط جوان و روزمره برند نمد؛ فیت آزادتر، پارچه‌های سبک و رنگ‌های تازه برای استایل کژوال مردانه.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('برند نمد', 'brand'), ('ال‌سی من', route)])])


# ---------------------------------------------------------------------------
# gallery
# ---------------------------------------------------------------------------
def gallery_page():
    route = 'gallery'
    cats = [('all', 'همه تصاویر'), ('lookbook', 'لوک‌بوک'), ('product', 'محصولات'), ('work', 'کارگاه و دوخت')]
    items = [
        ('p-001.webp', 'lookbook', 'استایل سرمه‌ای', 'کت‌وشلوار مجلسی'),
        ('p-002.webp', 'lookbook', 'روزهای پاییزی', 'پولیور و شلوار پارچه‌ای'),
        ('p-003.webp', 'product', 'پیراهن راه‌راه', 'کالکشن تابستان ۱۴۰۵'),
        ('p-004.webp', 'lookbook', 'استایل رسمی', 'کت‌وشلوار دبل‌برست'),
        ('p-005.webp', 'product', 'هودی کرم', 'کالکشن کژوال'),
        ('p-006.webp', 'work', 'برش پارچه', 'کارگاه کاوینیک'),
        ('p-007.webp', 'work', 'چرخ خیاطی', 'خط تولید نمد'),
        ('p-008.webp', 'lookbook', 'کفش و شلوار', 'استایل روزمره'),
        ('p-009.webp', 'product', 'شلوار جین', 'کالکشن جین'),
        ('p-010.webp', 'work', 'اتوکشی نهایی', 'کنترل کیفیت'),
        ('p-011.webp', 'lookbook', 'استایل زمستانی', 'پولیور و اورکت'),
        ('p-012.webp', 'product', 'ست روزمره', 'پیرهن و شلوار هماهنگ'),
        ('p-013.webp', 'lookbook', 'پولوشرت سبز', 'استایل نیمه‌رسمی'),
        ('p-014.webp', 'work', 'بسته‌بندی سفارش', 'آماده ارسال'),
        ('p-015.webp', 'product', 'پیراهن تابستونی', 'کتان و لینن'),
        ('p-016.webp', 'lookbook', 'استایل شهری', 'کت تک و شلوار روشن'),
        ('p-017.webp', 'product', 'کفش روزمره', 'کالکشن کفش'),
        ('p-018.webp', 'work', 'کنترل درزها', 'کنترل کیفیت دوخت'),
    ]
    filters = ''.join('<button type="button" data-gallery-filter="%s" aria-pressed="%s">%s</button>' % (
        k, 'true' if k == 'all' else 'false', e(lbl)) for k, lbl in cats)
    tiles = ''
    for i, (pin, cat, title, sub) in enumerate(items):
        w, h = pin_dims(pin)
        src = asset('assets/images/pinterest/' + pin)
        tiles += (
            '<button class="gallery-item" type="button" data-cat="%s" data-lightbox data-src="%s" data-alt="%s" '
            'data-title="%s" data-caption="%s" aria-label="بزرگ‌نمایی تصویر %s">'
            '<img src="%s" alt="%s" width="%d" height="%d" loading="%s" decoding="async">'
            '<span class="gallery-item__cap"><strong>%s</strong><span>%s</span></span></button>'
        ) % (cat, e(src), e('تصویر %s از گالری نمد: %s' % (title, sub)), e(title), e(sub), e(title),
             e(src), e('تصویر %s از گالری نمد، %s' % (title, sub)), w, h, 'eager' if i < 3 else 'lazy', e(title), e(sub))
    body = page_hero('گالری تصاویر نمد', 'تصاویری از لوک‌بوک، محصولات و پشت صحنه کارگاه کاوینیک؛ برای دیدن بزرگ‌تر هر تصویر روی آن بزنید.',
                     [('خانه', ''), ('گالری تصاویر', None)],
                     meta=[('eye', '%s تصویر' % fa(len(items))), ('grid', 'لوک‌بوک، محصولات و کارگاه')])
    body += '<section class="section section--tight"><div class="container">' \
            '<div class="blog-filter" role="group" aria-label="فیلتر دسته‌بندی گالری">%s</div>' \
            '<div class="gallery-grid">%s</div></div></section>' % (filters, tiles)
    body += cta_band('از دیدن تا پوشیدن',
                     'تصویرهایی که دوست داشتید را در کالکشن نمد پیدا کنید.',
                     [('products', '', 'مشاهده محصولات', 'btn btn--gold', True),
                      ('gallery', '', 'بازگشت به بالای گالری', 'btn btn--ghost-light', False)])
    return dict(route=route, page='gallery', active='', title='گالری تصاویر | نمد',
                desc='گالری تصاویر نمد شامل لوک‌بوک استایل مردانه، عکس محصولات و صحنه‌هایی از کارگاه دوخت کاوینیک در تهران.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('گالری تصاویر', route)])])


# ---------------------------------------------------------------------------
# news / services / sets
# ---------------------------------------------------------------------------
def news_page():
    route = 'news'
    cards = [
        ('۲۸ آذر ۱۴۰۵', 'جشنواره زمستانه نمد با تخفیف تا ۳۰ درصد', 'کالکشن منتخب پاییز و زمستان شامل کت‌وشلوار، پولیور و کت‌های تک با تخفیف ویژه تا پایان فصل عرضه می‌شود.', ('products', 'sale=1', 'دیدن محصولات تخفیف‌دار')),
        ('۱۵ آذر ۱۴۰۵', 'راه‌اندازی سامانه استعلام آنلاین گارانتی', 'از این پس می‌توانید شناسه گارانتی محصولات نمد را در صفحه خدمات پس از فروش وارد کنید و وضعیت پوشش را ببینید.', ('AfterSalesService', '', 'استعلام گارانتی')),
        ('۲ آذر ۱۴۰۵', 'کالکشن پاییز و زمستان ۱۴۰۵ به فروشگاه آمد', 'پولیورهای جدید، شلوارهای پارچه‌ای سرمه‌ای و ست‌های روزمره در دسته‌بندی‌های تازه به کالکشن اضافه شدند.', ('products', '', 'مشاهده کالکشن')),
        ('۱۸ آبان ۱۴۰۵', 'شرایط تازه خرید عمده برای مزون‌ها', 'تخفیف پلکانی تا ۱۸ درصد برای سفارش‌های عمده از ۱۰ عدد به بالا و امکان ارسال سازمانی فراهم شد.', ('BulkPurchase', '', 'اطلاعات خرید عمده')),
        ('۳ آبان ۱۴۰۵', 'بازگشایی فروشگاه سهروردی با چیدمان جدید', 'فروشگاه نمد در خیابان سهروردی با فضای تازه، اتاق پرو بزرگ‌تر و بخش مشاوره استایل بازگشایی شد.', ('contact', '', 'نشانی فروشگاه')),
        ('۲۰ مهر ۱۴۰۵', 'مجله نمد راه‌اندازی شد', 'از این پس مقاله‌های کاربردی درباره استایل، پارچه‌شناسی و نگهداری پوشاک در بخش مجله منتشر می‌شود.', ('blogs', '', 'رفتن به مجله')),
    ]
    feat = cards[0]
    fbody = (
        '<div class="news-feature"><div class="news-feature__media">%s</div>'
        '<div class="news-feature__body"><div class="news-card__meta"><span>%s</span><span class="dot"></span><span>خبر ویژه</span></div>'
        '<h2 style="font-size:clamp(1.4rem,2.6vw,2rem);margin:8px 0">%s</h2><p>%s</p>'
        '<div class="mt-16">%s</div></div></div>'
    ) % (pin_img('p-055.webp', 'کالکشن زمستانی نمد با تخفیف ویژه', eager=True), e(feat[0]), e(feat[1]), e(feat[2]),
         link_more(feat[3][0], feat[3][2], query=feat[3][1]))
    rest = ''.join(
        '<article class="news-card"><div class="news-card__meta"><span>%s</span><span class="dot"></span><span>اخبار نمد</span></div>'
        '<h3>%s</h3><p>%s</p>%s</article>' % (e(d), e(t), e(txt), link_more(rt, lbl, query=q))
        for d, t, txt, (rt, q, lbl) in cards[1:])
    body = page_hero('اخبار و رویدادهای نمد', 'تازه‌ترین خبرها درباره کالکشن‌ها، جشنواره‌ها، فروشگاه و خدمات نمد.',
                     [('خانه', ''), ('اخبار و رویدادها', None)])
    body += '<section class="section section--tight"><div class="container">%s<div class="news-grid mt-32">%s</div></div></section>' % (fbody, rest)
    body += cta_band('هیچ خبری را از دست ندهید',
                     'با عضویت در خبرنامه نمد، از کالکشن‌ها و جشنواره‌های تازه باخبر شوید.',
                     [('blogs', '', 'خواندن مجله نمد', 'btn btn--gold', True),
                      ('products', '', 'مشاهده محصولات', 'btn btn--ghost-light', False)])
    return dict(route=route, page='news', active='', title='اخبار و رویدادها | نمد',
                desc='آخرین اخبار نمد: جشنواره‌ها و تخفیف‌ها، کالکشن‌های جدید، سامانه استعلام گارانتی، خرید عمده و رویدادهای فروشگاه سهروردی.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('اخبار و رویدادها', route)])])


def services_page():
    route = 'services'
    svcs = [
        ('p-056.webp', 'مشاوره استایل و سایز', 'در انتخاب سایز، رنگ و ست کردن لباس تردید دارید؟ کارشناسان نمد آنلاین و تلفنی رایگان راهنمایی‌تان می‌کنند تا خریدی بی‌پشیمانی داشته باشید.', ('consultation', '', 'درخواست مشاوره')),
        ('p-057.webp', 'اصلاح سایز و تعمیر', 'کوتاه کردن آستین، جمع کردن کمر یا تعمیر دکمه‌ها؛ خدمات خیاطی نمد با هزینه مناسب و کیفیت کارگاهی انجام می‌شود.', ('consultation', '', 'ثبت درخواست')),
        ('p-058.webp', 'گارانتی دوخت و پارچه', 'محصولات نمد دارای گارانتی دوخت و پارچه هستند. شناسه گارانتی را آنلاین استعلام کنید و از خدمات رایگان دوره گارانتی استفاده کنید.', ('AfterSalesService', '', 'استعلام گارانتی')),
        ('p-059.webp', 'خرید عمده و سازمانی', 'فروشگاه‌ها و مزون‌ها می‌توانند با تخفیف پلکانی تا ۱۸ درصد و بسته‌بندی اختصاصی از نمد خرید عمده کنند.', ('BulkPurchase', '', 'اطلاعات بیشتر')),
        ('p-060.webp', 'ارسال و تحویل سریع', 'پست پیشتاز برای سراسر ایران، پیک تهران برای تحویل همان روز و امکان تحویل حضوری از فروشگاه سهروردی.', ('guid', '', 'راهنمای خرید')),
        ('p-061.webp', 'تعویض تا ۷ روز', 'اگر سایز یا رنگ مناسب نبود، تا ۷ روز پس از تحویل می‌توانید کالا را با شرایط مشخص‌شده تعویض یا بازگردانید.', ('returncondition', '', 'شرایط مرجوعی')),
    ]
    cards = ''.join(
        '<article class="service-card"><div class="service-card__media">%s</div>'
        '<div class="service-card__body"><span class="service-num">%s</span><h2>%s</h2><p>%s</p>'
        '<div class="mt-16">%s</div></div></article>' % (
            pin_img(img, 'خدمات نمد: %s' % t), fa(i + 1), e(t), e(d), link_more(rt, lbl, query=q))
        for i, (img, t, d, (rt, q, lbl)) in enumerate(svcs))
    body = page_hero('خدمات نمد', 'از مشاوره انتخاب سایز تا گارانتی، تعمیر، خرید عمده و ارسال سریع؛ همه چیزهایی که پس از خرید هم کنار شماست.',
                     [('خانه', ''), ('خدمات نمد', None)],
                     meta=[('shield', 'گارانتی دوخت'), ('scissors', 'اصلاح سایز'), ('truck', 'ارسال سراسری')])
    body += '<section class="section section--tight"><div class="container">%s</div></section>' % cards
    body += cta_band('سوالی درباره خدمات ما دارید؟',
                     'تیم پشتیبانی نمد پاسخ‌گوی شماست.',
                     [('contact', '', 'ارتباط با ما', 'btn btn--gold', True),
                      ('faq', '', 'سوالات متداول', 'btn btn--ghost-light', False)])
    return dict(route=route, page='services', active='', title='خدمات نمد | مشاوره، گارانتی، اصلاح سایز و خرید عمده',
                desc='خدمات فروشگاه نمد: مشاوره استایل و سایز، اصلاح سایز و تعمیر، گارانتی دوخت و پارچه، خرید عمده، ارسال سریع و تعویض ۷ روزه.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('خدمات نمد', route)])])


def sets_page():
    route = 'sets'
    set_ids = [28, 62, 63, 39, 41, 46, 50]
    set_products = [P_BY_ID[i] for i in set_ids if i in P_BY_ID]
    rows = ''
    for i, p in enumerate(set_products[:5]):
        tw, th = product_dims(p)
        pimg = img_tag(p['img_path'], p['name'], tw, th)
        sub = ('%s٪ تخفیف' % fa(discount_pct(p))) if p.get('old') else 'دوخت تهران'
        rows += (
            '<div class="set-row"><span class="set-row__num">%s</span>'
            '<div class="set-row__img">%s</div>'
            '<div class="set-row__info"><a class="set-row__name" href="%s">%s</a>'
            '<span class="set-row__meta">%s</span></div>'
            '<div class="set-row__price"><strong>%s</strong><span class="set-row__meta">%s</span></div>'
            '<a class="btn btn--outline btn--sm" href="%s">مشاهده</a></div>'
        ) % (fa(i + 1), pimg, url(product_route(p)), e(p['name']), e(cat_name(p)), e(toman(p['price'])), e(sub), url(product_route(p)))
    body = page_hero('ست‌های مردانه نمد', 'ست کردن را ساده کنید؛ پیرهن و شلوار، ست‌های روزمره و ست‌های مجلسی که از قبل با هم هماهنگ شده‌اند.',
                     [('خانه', ''), ('ست‌های مردانه', None)],
                     meta=[('grid', '%s ست موجود' % fa(len(set_products))), ('heart', 'هماهنگ از قبل'), ('truck', 'ارسال سراسری')])
    body += '<section class="section section--paper"><div class="container">' \
            '<div class="two-col two-col--center"><div>%s</div><div>%s<div class="sets-seal mt-16" style="position:static">' \
            '<strong>ست کامل</strong><span>بدون دغدغه هماهنگی</span></div></div></div></div></section>' % (
                prose('<h2>چرا ست بخریم؟</h2><p>انتخاب ست‌های هماهنگ نمد زمان خرید را کوتاه می‌کند و تضمین می‌کند '
                      'رنگ و پارچه اجزا با هم جور باشند. ست‌های روزمره ما برای محل کار و بیرون‌رفتن‌های عصرگاهی '
                      'طراحی شده‌اند و در کنار آن‌ها ست‌های پیرهن و شلوار مجلسی هم برای مراسم‌ها عرضه می‌شود.</p>'
                      '<p>در صورت نیاز می‌توانید اجزای یک ست را جداگانه هم بخرید؛ کافی است در صفحه هر محصول سایز خود را انتخاب کنید.</p>'),
                '<div class="sets-list">%s</div>' % rows)
    body += '<section class="section"><div class="container">%s<div class="product-grid">%s</div>' \
            '<div class="mt-32 text-center"><a class="btn btn--primary btn--lg" href="%s">مشاهده همه ست‌های مردانه%s</a></div>' \
            '</div></section>' % (
                section_head('کالکشن ست‌ها', 'ست‌های موجود در <span>فروشگاه</span>', link=('products/مت-مردانه', 'دسته‌بندی ست‌های مردانه')),
                ''.join(product_card(p) for p in set_products), url('products/مت-مردانه'), arrow_left())
    body += cta_band('ست مورد علاقه‌تان را پیدا نکردید؟',
                     'با مشاوره استایل نمد، ست اختصاصی خود را از بین محصولات کالکشن بچینید.',
                     [('consultation', '', 'مشاوره استایل', 'btn btn--gold', True),
                      ('products', '', 'همه محصولات', 'btn btn--ghost-light', False)])
    return dict(route=route, page='sets', active='', title='ست‌های مردانه | ست پیرهن و شلوار، روزمره و مجلسی | نمد',
                desc='ست‌های هماهنگ مردانه نمد: ست‌های روزمره، ست پیرهن و شلوار و ست‌های مجلسی با رنگ‌بندی هماهنگ و دوخت تهران.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('ست‌های مردانه', route)])])


# ---------------------------------------------------------------------------
# profile
# ---------------------------------------------------------------------------
NAV = [
    ('profile', 'پیشخوان', 'home', 'profile'),
    ('profile/accountorder', 'سفارش‌های من', 'box', 'profile/accountorder'),
    ('profile/liked', 'علاقه‌مندی‌ها', 'heart', 'profile/liked'),
    ('profile/addresses', 'آدرس‌ها', 'pin', 'profile/addresses'),
    ('profile/editprofile', 'اطلاعات حساب', 'user', 'profile/editprofile'),
    ('profile/wallet', 'کیف پول', 'wallet', 'profile/wallet'),
    ('profile/score', 'امتیاز وفاداری', 'star', 'profile/score'),
    ('profile/waranties', 'گارانتی‌های من', 'shield', 'profile/waranties'),
    ('profile/installs', 'خرید اقساطی', 'clock', 'profile/installs'),
    ('profile/packages', 'بسته‌های من', 'gift', 'profile/packages'),
    ('profile/userProduct', 'محصولات من', 'bag', 'profile/userProduct'),
    ('profile/BulkPurchase', 'درخواست‌های عمده', 'grid', 'profile/BulkPurchase'),
]


def profile_ctx(route, h1, sub, main, title, desc):
    active_key = route
    if route == 'profile/wallet/pickup': active_key = 'profile/wallet'
    if route == 'profile/score/history': active_key = 'profile/score'
    nav = ''.join('<a href="%s"%s>%s<span>%s</span></a>' % (
        url(r), ' aria-current="page"' if r == active_key else '', icon(ic), e(lbl)) for r, lbl, ic, _ in NAV)
    side = (
        '<aside class="profile-side"><div class="profile-user"><span class="profile-user__avatar">م</span>'
        '<div><strong>کاربر مهمان</strong><span>۰۹۱۲۵۵۵۱۱۲۲</span></div></div>'
        '<nav class="profile-nav" aria-label="منوی حساب کاربری">%s<hr class="profile-nav__sep">'
        '<button type="button" class="logout" data-logout>%s خروج از حساب</button></nav></aside>'
    ) % (nav, icon('arrowLeft'))
    main_html = '<div class="profile-main"><div class="profile-main__head"><div><h1>%s</h1><p>%s</p></div></div>%s</div>' % (
        e(h1), e(sub), main)
    body = '<div class="container"><div class="profile-layout">%s%s</div></div>' % (side, main_html)
    full_desc = (desc.strip().rstrip('.') + '. صفحه‌ای از بخش حساب کاربری نمایشی نمد برای مشاهده و مدیریت اطلاعات خرید، گارانتی و خدمات پس از فروش.')
    return dict(route=route, page='profile', active='', title='%s | حساب کاربری نمد' % title, desc=full_desc,
                body=body, noindex=True)


def profile_dashboard():
    route = 'profile'
    orders = [
        ('NM-۴۸۲۱۹۰', '۲۴ آذر ۱۴۰۵', '۱۲٬۴۵۰٬۰۰۰ تومان', 'در حال ارسال', 'status-chip--navy'),
        ('NM-۴۷۱۰۳۴', '۹ آذر ۱۴۰۵', '۵٬۰۰۰٬۰۰۰ تومان', 'تحویل شده', ''),
        ('NM-۴۵۸۷۲۱', '۲۱ آبان ۱۴۰۵', '۱۰٬۰۰۰٬۰۰۰ تومان', 'تحویل شده', ''),
    ]
    rows = ''.join('<tr><td><strong><span dir="ltr">%s</span></strong></td><td>%s</td><td>%s</td>'
                   '<td><span class="status-chip %s">%s</span></td>'
                   '<td><a class="link-more" href="%s">جزئیات</a></td></tr>' % (
                       o[0], e(o[1]), e(o[2]), o[4], e(o[3]), url('profile/accountorder')) for o in orders)
    main = (
        '<div class="stat-grid">'
        '<a class="stat-card" href="%s"><span class="stat-card__icon">%s</span><strong>۲</strong><span>سفارش در جریان</span></a>'
        '<a class="stat-card" href="%s"><span class="stat-card__icon">%s</span><strong>۱٬۲۵۰٬۰۰۰ تومان</strong><span>موجودی کیف پول</span></a>'
        '<a class="stat-card" href="%s"><span class="stat-card__icon">%s</span><strong>۳۴۰</strong><span>امتیاز وفاداری</span></a>'
        '<a class="stat-card" href="%s"><span class="stat-card__icon">%s</span><strong>مشاهده</strong><span>علاقه‌مندی‌ها</span></a>'
        '</div>'
        '<div class="panel"><div class="panel__head"><h2>آخرین سفارش‌ها</h2>%s</div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>کد سفارش</th><th>تاریخ</th><th>مبلغ</th><th>وضعیت</th><th></th></tr></thead>'
        '<tbody>%s</tbody></table></div></div>'
        '<div class="panel"><div class="panel__head"><h2>نشانی پیش‌فرض</h2>%s</div>'
        '<p style="font-size:.88rem;line-height:2">آرمان رضایی · تهران، خیابان سهروردی، کوچه فرهاد، پلاک ۴، واحد ۲ · کدپستی ۱۶۸۷۹۴۳۱۱۲ · ۰۹۱۲۵۵۵۱۱۲۲</p></div>'
    ) % (url('profile/accountorder'), icon('box'), url('profile/wallet'), icon('wallet'), url('profile/score'), icon('star'),
         url('profile/liked'), icon('heart'), link_more('profile/accountorder', 'همه سفارش‌ها'), rows,
         link_more('profile/addresses', 'مدیریت آدرس‌ها'))
    return profile_ctx(route, 'پیشخوان', 'خلاصه حساب کاربری شما در یک نگاه', main, 'پیشخوان', 'پیشخوان حساب کاربری نمد؛ سفارش‌ها، کیف پول، امتیاز وفاداری و نشانی پیش‌فرض.')


def profile_orders():
    route = 'profile/accountorder'
    data = [
        ('NM-۴۸۲۱۹۰', '۲۴ آذر ۱۴۰۵', 'کت و شلوار الوانو ۰۵۰۱، پیراهن تابستونی راه‌راه', '۱۲٬۴۵۰٬۰۰۰', 'در حال ارسال', 'status-chip--navy'),
        ('NM-۴۷۱۰۳۴', '۹ آذر ۱۴۰۵', 'کفش روزمره مردانه ۴۴۵۴۸ سفید', '۵٬۰۰۰٬۰۰۰', 'تحویل شده', ''),
        ('NM-۴۵۸۷۲۱', '۲۱ آبان ۱۴۰۵', 'کت و شلوار مردانه الوانو ۰۵۰۱', '۱۰٬۰۰۰٬۰۰۰', 'تحویل شده', ''),
        ('NM-۴۴۰۲۱۷', '۲ آبان ۱۴۰۵', 'ست روزمره مردانه ۱۴۱۰۰۹', '۱۵٬۰۰۰٬۰۰۰', 'مرجوع شده', 'status-chip--red'),
        ('NM-۴۳۱۹۰۸', '۱۲ مهر ۱۴۰۵', 'پولیور خاکستری مردانه', '۲۰٬۰۰۰٬۰۰۰', 'لغو شده', 'status-chip--grey'),
    ]
    rows = ''.join(
        '<tr><td><strong><span dir="ltr">%s</span></strong></td><td>%s</td><td class="wrap-cell">%s</td><td>%s تومان</td>'
        '<td><span class="status-chip %s">%s</span></td><td><button class="btn btn--outline btn--sm" type="button" data-demo-toast="جزئیات سفارش در نسخه نمایشی در دسترس نیست.">جزئیات</button></td></tr>'
        % (a, e(b), e(c), e(d), f, e(st)) for a, b, c, d, st, f in data)
    main = (
        '<div class="panel"><div class="panel__head"><h2>همه سفارش‌ها</h2><span class="kicker-note">۵ سفارش نمایشی</span></div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>کد سفارش</th><th>تاریخ ثبت</th><th>محصولات</th>'
        '<th>مبلغ</th><th>وضعیت</th><th>عملیات</th></tr></thead><tbody>%s</tbody></table></div></div>'
        '<div class="panel"><div class="panel__head"><h2>پیگیری سفارش در جریان</h2></div>'
        '<p class="muted mb-16" style="font-size:.86rem">سفارش NM-۴۸۲۱۹۰ بسته‌بندی شده و تحویل پست پیشتاز شده است.</p>'
        '<div class="progress" aria-label="مرحله ارسال"><span style="width:70%%"></span></div>'
        '<div class="mt-16" style="display:flex;gap:10px;flex-wrap:wrap">%s %s</div></div>'
    ) % (rows, link_more('AfterSalesService', 'استعلام گارانتی'), link_more('contact', 'تماس با پشتیبانی'))
    return profile_ctx(route, 'سفارش‌های من', 'تاریخچه و وضعیت سفارش‌های شما', main, 'سفارش‌های من', 'تاریخچه سفارش‌های کاربر در فروشگاه نمد.')


def profile_addresses():
    route = 'profile/addresses'
    add_btn = ('<button class="btn btn--primary btn--sm" type="button" data-demo-toast="افزودن نشانی در نسخه نمایشی فعال نیست.">%s افزودن نشانی جدید</button>' % icon('plus'))
    main = (
        '<div class="panel"><div class="panel__head"><h2>نشانی‌های ذخیره‌شده</h2>%s</div>'
        '<div class="address-grid">'
        '<div class="address-card is-default"><h3>آرمان رضایی <span class="status-chip">پیش‌فرض</span></h3>'
        '<p>تهران، خیابان سهروردی، کوچه فرهاد، پلاک ۴، واحد ۲<br>کدپستی: ۱۶۸۷۹۴۳۱۱۲ · ۰۹۱۲۵۵۵۱۱۲۲</p>'
        '<div class="address-card__actions"><button type="button" data-demo-toast="ویرایش آدرس در نسخه نمایشی فعال نیست.">ویرایش</button>'
        '<button type="button" data-demo-toast="این آدرس پیش‌فرض و قابل حذف نیست.">حذف</button></div></div>'
        '<div class="address-card"><h3>دفتر کار</h3>'
        '<p>تهران، خیابان ولیعصر، بالاتر از پارک ساعی، برج نگین، طبقه ۵، واحد ۱۲<br>کدپستی: ۱۹۶۸۷۴۳۱۱۵ · ۰۲۱۸۸۷۷۶۶۵۵</p>'
        '<div class="address-card__actions"><button type="button" data-demo-toast="ویرایش آدرس در نسخه نمایشی فعال نیست.">ویرایش</button>'
        '<button type="button" data-demo-toast="حذف آدرس در نسخه نمایشی فعال نیست.">حذف</button>'
        '<button type="button" data-demo-toast="این آدرس به عنوان پیش‌فرض انتخاب شد.">انتخاب به عنوان پیش‌فرض</button></div></div>'
        '</div></div>'
    ) % add_btn
    return profile_ctx(route, 'آدرس‌ها', 'نشانی‌های تحویل سفارش‌های شما', main, 'آدرس‌ها', 'مدیریت نشانی‌های تحویل سفارش در حساب کاربری نمد.')


def profile_edit():
    route = 'profile/editprofile'
    main = (
        '<div class="panel" data-form-scope><div class="panel__head"><h2>اطلاعات حساب</h2></div>'
        '<form data-demo-form data-hide-on-success data-keep-values><div class="form-grid">'
        '<div class="field"><label for="epName">نام و نام خانوادگی</label><input class="input" id="epName" type="text" value="آرمان رضایی" autocomplete="name"></div>'
        '<div class="field"><label for="epPhone">شماره موبایل</label><input class="input phone-input" id="epPhone" type="tel" inputmode="numeric" value="۰۹۱۲۵۵۵۱۱۲۲" autocomplete="tel"></div>'
        '<div class="field"><label for="epEmail">ایمیل</label><input class="input" id="epEmail" type="email" value="arman@example.com" autocomplete="email" dir="ltr"></div>'
        '<div class="field"><label for="epBirth">تاریخ تولد</label><input class="input" id="epBirth" type="text" placeholder="مثلاً ۱۳۷۰/۰۵/۱۲"></div>'
        '<div class="field"><label for="epGender">جنسیت</label><select class="select" id="epGender"><option>مرد</option><option>زن</option><option>ترجیح می‌دهم نگویم</option></select></div>'
        '<div class="field"><label for="epCity">شهر</label><input class="input" id="epCity" type="text" value="تهران"></div>'
        '</div><div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap">'
        '<button class="btn btn--primary" type="submit">ذخیره تغییرات</button>'
        '<button class="btn btn--ghost" type="button" data-demo-toast="تغییر رمز عبور در نسخه نمایشی فعال نیست.">تغییر رمز عبور</button></div></form>%s</div>'
    ) % form_success('اطلاعات حساب شما ذخیره شد. (نمایشی)')
    return profile_ctx(route, 'اطلاعات حساب', 'ویرایش مشخصات شخصی و اطلاعات تماس', main, 'اطلاعات حساب', 'ویرایش نام، شماره تماس و اطلاعات حساب کاربری نمد.')


def profile_liked():
    route = 'profile/liked'
    main = (
        '<div class="product-grid" data-wishlist-grid></div>'
        '<div class="empty-state" data-wishlist-empty hidden><span class="empty-state__icon">%s</span>'
        '<h2>هنوز محصولی را به علاقه‌مندی‌ها اضافه نکرده‌اید</h2>'
        '<p>روی قلب کنار هر محصول بزنید تا اینجا ذخیره شود و بعداً راحت پیدایش کنید.</p>'
        '<a class="btn btn--primary" href="%s">مشاهده محصولات%s</a></div>'
    ) % (icon('heart'), url('products'), arrow_left())
    return profile_ctx(route, 'علاقه‌مندی‌ها', 'محصولاتی که قلب‌شان را زده‌اید', main, 'علاقه‌مندی‌ها', 'فهرست محصولات مورد علاقه کاربر در فروشگاه نمد.')


def profile_wallet():
    route = 'profile/wallet'
    tx = [
        ('۲۶ آذر ۱۴۰۵', 'بازگشت وجه سفارش مرجوعی NM-۴۴۰۲۱۷', '+ ۱۵٬۰۰۰٬۰۰۰', 'status-chip'),
        ('۲۴ آذر ۱۴۰۵', 'پرداخت سفارش NM-۴۸۲۱۹۰', '− ۱۲٬۴۵۰٬۰۰۰', 'status-chip--grey'),
        ('۲۰ آذر ۱۴۰۵', 'هدیه عضویت در باشگاه مشتریان نمد', '+ ۱۰۰٬۰۰۰', 'status-chip'),
        ('۱۲ آذر ۱۴۰۵', 'شارژ کیف پول از درگاه بانکی', '+ ۲٬۰۰۰٬۰۰۰', 'status-chip'),
        ('۹ آذر ۱۴۰۵', 'پرداخت سفارش NM-۴۷۱۰۳۴', '− ۵٬۰۰۰٬۰۰۰', 'status-chip--grey'),
    ]
    rows = ''.join('<tr><td>%s</td><td class="wrap-cell">%s</td><td><strong>%s تومان</strong></td><td><span class="%s">%s</span></td></tr>' % (
        e(d), e(t), e(a), 'status-chip' if a.startswith('+') else 'status-chip status-chip--grey',
        'واریز' if a.startswith('+') else 'برداشت') for d, t, a, _ in tx)
    main = (
        '<div class="wallet-card"><div class="wallet-card__label">موجودی کیف پول نمد</div>'
        '<div class="wallet-card__amount">۱٬۲۵۰٬۰۰۰<small>تومان</small></div>'
        '<div class="wallet-card__foot"><span>NM-WALLET-0912</span>'
        '<button class="btn btn--gold btn--sm" type="button" data-demo-toast="شارژ کیف پول در نسخه نمایشی فعال نیست.">%s شارژ کیف پول</button></div></div>'
        '<div class="panel"><div class="panel__head"><h2>تراکنش‌های اخیر</h2>%s</div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>تاریخ</th><th>شرح</th><th>مبلغ</th><th>نوع</th></tr></thead>'
        '<tbody>%s</tbody></table></div></div>'
    ) % (icon('plus'), link_more('profile/wallet/pickup', 'کد پرداخت حضوری'), rows)
    return profile_ctx(route, 'کیف پول', 'موجودی و تراکنش‌های کیف پول شما', main, 'کیف پول', 'کیف پول کاربر در نمد؛ موجودی، شارژ و تراکنش‌های اخیر.')


def profile_pickup():
    route = 'profile/wallet/pickup'
    main = (
        '<div class="panel"><div class="panel__head"><h2>پرداخت حضوری با کیف پول</h2></div>'
        '<p class="muted" style="font-size:.88rem;line-height:2">برای پرداخت حضوری در فروشگاه سهروردی، این کد را به فروشنده '
        'نشان دهید تا مبلغ از کیف پول شما کسر شود. اعتبار کد تا ۲۴ ساعت پس از ساخت معتبر است.</p>'
        '<div class="pickup-code"><span>کد پرداخت یک‌بارمصرف</span><strong>NM-PAY-4821</strong>'
        '<span>اعتبار تا ۲۴ ساعت · قابل استفاده در فروشگاه سهروردی</span></div>'
        '<div class="info-grid"><div class="info-tile"><span>مبلغ قابل پرداخت</span><strong>۱٬۲۵۰٬۰۰۰ تومان</strong></div>'
        '<div class="info-tile"><span>وضعیت کد</span><strong>فعال</strong></div>'
        '<div class="info-tile"><span>نشانی فروشگاه</span><strong>سهروردی، کوچه فرهاد، پلاک ۴</strong></div>'
        '<div class="info-tile"><span>ساعات کاری</span><strong>شنبه تا چهارشنبه ۱۰ تا ۲۰</strong></div></div>'
        '<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap">'
        '<button class="btn btn--primary" type="button" data-demo-toast="کد پرداخت جدید ساخته شد. (نمایشی)">%s ساخت کد جدید</button>%s</div></div>'
    ) % (icon('refresh'), link_more('profile/wallet', 'بازگشت به کیف پول'))
    return profile_ctx(route, 'کد پرداخت حضوری', 'پرداخت در فروشگاه با موجودی کیف پول', main, 'کد پرداخت حضوری', 'ساخت کد یک‌بارمصرف برای پرداخت حضوری از کیف پول نمد.')


def profile_score():
    route = 'profile/score'
    earn = (
        '<div class="value-grid">' +
        value_card('bag', 'هر خرید', 'به ازای هر ۱۰۰٬۰۰۰ تومان خرید، ۱۰ امتیاز به حساب شما اضافه می‌شود.') +
        value_card('user', 'تکمیل پروفایل', 'با تکمیل اطلاعات حساب و ثبت اولین سفارش، ۵۰ امتیاز هدیه بگیرید.') +
        value_card('heart', 'دعوت از دوستان', 'با معرفی نمد به دوستان خود و اولین خرید آن‌ها، ۱۰۰ امتیاز بگیرید.') +
        '</div>')
    main = (
        '<div class="panel"><div class="panel__head"><h2>امتیاز وفاداری شما</h2>%s</div>'
        '<div class="score-head"><strong>۳۴۰ امتیاز</strong><span class="status-chip status-chip--gold">سطح نقره‌ای</span></div>'
        '<div class="progress" aria-label="پیشرفت تا سطح طلایی"><span style="width:68%%"></span></div>'
        '<p class="kicker-note mt-16">۱۶۰ امتیاز دیگر تا رسیدن به سطح طلایی (۵۰۰ امتیاز) باقی مانده است.</p>'
        '<div class="info-grid mt-24"><div class="info-tile"><span>ارزش هر امتیاز</span><strong>۱٬۰۰۰ تومان</strong></div>'
        '<div class="info-tile"><span>امتیاز قابل استفاده</span><strong>۳۴۰ امتیاز</strong></div>'
        '<div class="info-tile"><span>تاریخ عضویت</span><strong>مهر ۱۴۰۵</strong></div>'
        '<div class="info-tile"><span>سطح بعدی</span><strong>طلایی از ۵۰۰ امتیاز</strong></div></div></div>'
        '<div class="panel"><div class="panel__head"><h2>راه‌های کسب امتیاز</h2></div>%s</div>'
    ) % (link_more('profile/score/history', 'تاریخچه امتیازها'), earn)
    return profile_ctx(route, 'امتیاز وفاداری', 'امتیازهای خود را جمع کنید و در خرید بعدی استفاده کنید', main, 'امتیاز وفاداری', 'امتیاز وفاداری کاربر در نمد؛ سطح، پیشرفت و راه‌های کسب امتیاز.')


def profile_score_history():
    route = 'profile/score/history'
    data = [
        ('۲۶ آذر ۱۴۰۵', 'خرید سفارش NM-۴۸۲۱۹۰', '+ ۱۲۴', 'status-chip'),
        ('۲۰ آذر ۱۴۰۵', 'هدیه عضویت در باشگاه مشتریان', '+ ۱۰۰', 'status-chip'),
        ('۲ آذر ۱۴۰۵', 'ثبت اولین سفارش', '+ ۵۰', 'status-chip'),
        ('۲۱ آبان ۱۴۰۵', 'خرید سفارش NM-۴۵۸۷۲۱', '+ ۱۰۰', 'status-chip'),
        ('۱۰ آبان ۱۴۰۵', 'استفاده از امتیاز در سفارش', '− ۳۴', 'status-chip--gold'),
        ('۳۰ مهر ۱۴۰۵', 'تکمیل اطلاعات پروفایل', '+ ۲۰', 'status-chip'),
    ]
    rows = ''.join('<tr><td>%s</td><td class="wrap-cell">%s</td><td><strong>%s</strong></td><td><span class="%s">%s</span></td></tr>' % (
        e(d), e(t), e(p), 'status-chip' if p.startswith('+') else 'status-chip status-chip--gold',
        'افزایش' if p.startswith('+') else 'کاهش') for d, t, p, _ in data)
    main = (
        '<div class="panel"><div class="panel__head"><h2>تاریخچه امتیازها</h2>%s</div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>تاریخ</th><th>شرح</th><th>امتیاز</th><th>نوع</th></tr></thead>'
        '<tbody>%s</tbody></table></div></div>'
    ) % (link_more('profile/score', 'بازگشت به امتیاز وفاداری'), rows)
    return profile_ctx(route, 'تاریخچه امتیازها', 'جزئیات افزایش و کاهش امتیازهای وفاداری', main, 'تاریخچه امتیازها', 'تاریخچه امتیازهای وفاداری کاربر در نمد.')


def profile_waranties():
    route = 'profile/waranties'
    data = [
        ('NM-1403-0451', 'کت‌وشلوار کلاسیک الوانو', '۱۴۰۳/۰۵/۰۹', '۱۴۰۶/۰۵/۰۹', 'فعال', ''),
        ('NM-1404-1027', 'پیراهن کتان تابستانی', '۱۴۰۴/۰۲/۱۸', '۱۴۰۵/۰۲/۱۸', 'فعال', ''),
        ('NM-1402-0098', 'پالتو جین کلاسیک', '۱۴۰۲/۰۹/۰۲', '۱۴۰۴/۰۹/۰۲', 'منقضی‌شده', 'status-chip--gold'),
    ]
    rows = ''.join('<tr><td><strong><span dir="ltr">%s</span></strong></td><td class="wrap-cell">%s</td><td>%s</td><td>%s</td>'
                   '<td><span class="status-chip %s">%s</span></td>'
                   '<td><a class="link-more" href="%s">مشاهده گارانتی</a></td></tr>' % (
                       s, e(n), e(b), e(x), f, e(st), url('AfterSalesService', query='serial=' + s)) for s, n, b, x, st, f in data)
    main = (
        '<div class="panel"><div class="panel__head"><h2>گارانتی‌های ثبت‌شده</h2>%s</div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>شناسه گارانتی</th><th>محصول</th><th>تاریخ خرید</th>'
        '<th>پایان گارانتی</th><th>وضعیت</th><th></th></tr></thead><tbody>%s</tbody></table></div>'
        '<p class="kicker-note mt-16">با انتخاب «مشاهده گارانتی» به صفحه استعلام خدمات پس از فروش می‌روید و نتیجه به‌صورت خودکار نمایش داده می‌شود.</p></div>'
    ) % (link_more('AfterSalesService', 'صفحه خدمات پس از فروش'), rows)
    return profile_ctx(route, 'گارانتی‌های من', 'وضعیت گارانتی دوخت و پارچه محصولات خریداری‌شده', main, 'گارانتی‌های من', 'فهرست گارانتی محصولات خریداری‌شده کاربر در نمد.')


def profile_installs():
    route = 'profile/installs'
    data = [
        ('NM-۴۸۲۱۹۰', 'کت و شلوار الوانو ۰۵۰۱', '۱۲٬۴۵۰٬۰۰۰', '۴٬۰۰۰٬۰۰۰', '۳ قسط', 'قسط دوم: ۱۰ دی ۱۴۰۵', 'status-chip--navy', '۶۸'),
        ('NM-۴۵۸۷۲۱', 'کت و شلوار مردانه الوانو ۰۵۰۱', '۱۰٬۰۰۰٬۰۰۰', '۱۰٬۰۰۰٬۰۰۰', '۲ قسط', 'تسویه‌شده', '', '۱۰۰'),
    ]
    cards = ''.join(
        '<div class="panel"><div class="panel__head"><h3 style="font-size:.95rem">سفارش <span dir="ltr">%s</span></h3>'
        '<span class="status-chip %s">%s</span></div>'
        '<p class="muted" style="font-size:.86rem">%s</p>'
        '<div class="info-grid mt-16"><div class="info-tile"><span>مبلغ کل</span><strong>%s تومان</strong></div>'
        '<div class="info-tile"><span>پرداخت‌شده</span><strong>%s تومان</strong></div>'
        '<div class="info-tile"><span>تعداد اقساط</span><strong>%s</strong></div>'
        '<div class="info-tile"><span>وضعیت</span><strong>%s</strong></div></div>'
        '<div class="progress mt-24" aria-label="پیشرفت پرداخت اقساط"><span style="width:%s%%"></span></div></div>' % (
            c, f, ('تسویه‌شده' if pct == '۱۰۰' else 'در حال پرداخت'), e(n), e(tot), e(paid), e(cnt), e(note), pct)
        for c, n, tot, paid, cnt, note, f, pct in data)
    main = cards + (
        '<div class="panel"><div class="panel__head"><h2>خرید اقساطی چطور کار می‌کند؟</h2></div>'
        '<p class="muted" style="font-size:.88rem;line-height:2">برای سفارش‌های بالای ۵٬۰۰۰٬۰۰۰ تومان امکان تقسیط تا ۳ قسط '
        'بدون بهره وجود دارد. قسط اول هنگام ثبت سفارش و اقساط بعدی هر ۳۰ روز پرداخت می‌شود. برای هماهنگی با پشتیبانی تماس بگیرید.</p>'
        '<div class="mt-16">%s</div></div>'
    ) % link_more('consultation', 'درخواست خرید اقساطی')
    return profile_ctx(route, 'خرید اقساطی', 'وضعیت اقساط سفارش‌های شما', main, 'خرید اقساطی', 'خرید اقساطی و وضعیت پرداخت اقساط سفارش‌ها در نمد.')


def profile_packages():
    route = 'profile/packages'
    data = [
        ('PKG-۱۰۲۷', 'بسته هدیه نمد', 'شال گردن، جاکلیدی چرمی و کارت هدیه', '۲ آذر ۱۴۰۵', 'تحویل شده', ''),
        ('PKG-۱۰۰۴', 'پکیج ست اداری', 'پیراهن مردانه، شلوار پارچه‌ای و کمربند', '۲۴ آبان ۱۴۰۵', 'در حال آماده‌سازی', 'status-chip--navy'),
        ('PKG-۰۹۸۱', 'بسته سورپرایز زمستانی', 'پولیور و کلاه بافت', '۱۰ آبان ۱۴۰۵', 'لغو شده', 'status-chip--grey'),
    ]
    rows = ''.join('<tr><td><strong><span dir="ltr">%s</span></strong></td><td>%s</td><td class="wrap-cell">%s</td><td>%s</td>'
                   '<td><span class="status-chip %s">%s</span></td></tr>' % (c, e(t), e(it), e(d), f, e(st)) for c, t, it, d, st, f in data)
    main = (
        '<div class="panel"><div class="panel__head"><h2>بسته‌های من</h2></div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>کد بسته</th><th>عنوان</th><th>محتویات</th><th>تاریخ</th><th>وضعیت</th></tr></thead>'
        '<tbody>%s</tbody></table></div></div>'
        '<div class="panel"><div class="panel__head"><h2>بسته هدیه نمد</h2></div>'
        '<p class="muted" style="font-size:.88rem;line-height:2">بسته‌های هدیه نمد شامل محصولات منتخب با جعبه و کارت تبریک '
        'هستند و مناسب هدیه دادن به همکاران، دوستان و مشتریان سازمانی‌اند. برای سفارش بسته هدیه با پشتیبانی تماس بگیرید.</p>'
        '<div class="mt-16">%s</div></div>'
    ) % (link_more('BulkPurchase', 'سفارش عمده'), rows)
    return profile_ctx(route, 'بسته‌های من', 'پکیج‌ها و بسته‌های هدیه سفارش‌داده‌شده', main, 'بسته‌های من', 'بسته‌های هدیه و پکیج‌های سفارش‌داده‌شده کاربر در نمد.')


def profile_products():
    route = 'profile/userProduct'
    purchased = [P_BY_ID[i] for i in (35, 58, 49, 62) if i in P_BY_ID]
    cards = product_cards(purchased)
    main = (
        '<div class="panel"><div class="panel__head"><h2>محصولات خریداری‌شده</h2><span class="kicker-note">۴ محصول نمایشی</span></div>'
        '<div class="product-grid">%s</div></div>'
        '<div class="panel"><div class="panel__head"><h2>ثبت نظر درباره محصولات</h2></div>'
        '<p class="muted" style="font-size:.88rem;line-height:2">خریداران محصولات نمد می‌توانند پس از تحویل سفارش، نظر و امتیاز '
        'خود را ثبت کنند تا به انتخاب دیگران کمک کند.</p>'
        '<div class="mt-16"><button class="btn btn--outline btn--sm" type="button" data-demo-toast="ثبت نظر در نسخه نمایشی فعال نیست.">ثبت نظر برای آخرین خرید</button></div></div>'
    ) % cards
    return profile_ctx(route, 'محصولات من', 'محصولاتی که از نمد خریداری کرده‌اید', main, 'محصولات من', 'فهرست محصولات خریداری‌شده کاربر در فروشگاه نمد.')


def profile_bulk():
    route = 'profile/BulkPurchase'
    data = [
        ('BR-۲۰۴۱', '۲۰ آذر ۱۴۰۵', '۴۰ عدد', 'پیراهن ساده تابستونی، پیراهن خنک تابستانی', 'در انتظار تماس کارشناس', 'status-chip--gold'),
        ('BR-۱۹۸۷', '۲ آبان ۱۴۰۵', '۲۵ عدد', 'هودی کلاه‌دار ۷۱۲۸۵ کرم، سویشرت', 'ثبت شده', 'status-chip--navy'),
        ('BR-۱۸۵۰', '۱۴ مهر ۱۴۰۵', '۶۰ عدد', 'پیراهن مردانه و شلوار، ست روزمره', 'تکمیل شده', ''),
    ]
    rows = ''.join('<tr><td><strong><span dir="ltr">%s</span></strong></td><td>%s</td><td>%s</td><td class="wrap-cell">%s</td>'
                   '<td><span class="status-chip %s">%s</span></td></tr>' % (c, e(d), e(q), e(it), f, e(st)) for c, d, q, it, st, f in data)
    main = (
        '<div class="panel"><div class="panel__head"><h2>درخواست‌های خرید عمده</h2></div>'
        '<div class="table-wrap"><table class="data-table"><thead><tr><th>کد درخواست</th><th>تاریخ</th><th>تعداد</th>'
        '<th>اقلام</th><th>وضعیت</th></tr></thead><tbody>%s</tbody></table></div></div>'
        '<div class="panel"><div class="panel__head"><h2>ثبت درخواست جدید</h2></div>'
        '<p class="muted" style="font-size:.88rem;line-height:2">برای ثبت سفارش عمده جدید، از صفحه خرید عمده محصولات را به سبد عمده '
        'اضافه کنید و فرم درخواست را پر کنید. تخفیف پلکانی از ۱۰ عدد شروع می‌شود.</p>'
        '<div class="mt-16">%s</div></div>'
    ) % (rows, link_more('BulkPurchase', 'صفحه خرید عمده'))
    return profile_ctx(route, 'درخواست‌های عمده', 'پیگیری درخواست‌های خرید عمده شما', main, 'درخواست‌های عمده', 'پیگیری درخواست‌های خرید عمده ثبت‌شده توسط کاربر در نمد.')


def not_found_page():
    body = (
        '<section class="section"><div class="container"><div class="error-page">'
        '<div class="error-code">۴۰۴</div>'
        '<h1 class="section-title">صفحه مورد نظر پیدا نشد</h1>'
        '<p class="section-lead" style="margin-inline:auto">ممکن است نشانی را اشتباه وارد کرده باشید یا این صفحه جابه‌جا شده باشد. '
        'از راه‌های زیر ادامه دهید.</p>'
        '<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center">'
        '<a class="btn btn--primary" href="%s">بازگشت به صفحه اصلی</a>'
        '<a class="btn btn--outline" href="%s">مشاهده محصولات</a>'
        '<button class="btn btn--ghost" type="button" data-open-search>%s جستجو در فروشگاه</button></div>'
        '<div class="mt-32" style="display:flex;gap:16px;flex-wrap:wrap;justify-content:center">%s%s%s</div>'
        '</div></div></section>'
    ) % (url(''), url('products'), icon('search'), link_more('blogs', 'مجله نمد'), link_more('faq', 'سوالات متداول'),
         link_more('contact', 'ارتباط با ما'))
    return dict(page='404', active='', title='صفحه پیدا نشد | نمد',
                desc='صفحه مورد نظر در فروشگاه نمد پیدا نشد. به صفحه اصلی برگردید یا محصولات را مرور کنید.',
                body=body, noindex=True)
