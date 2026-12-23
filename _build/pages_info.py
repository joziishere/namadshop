# -*- coding: utf-8 -*-
"""About pages, service pages, FAQ, guides, legal pages and auth."""
from kit import *  # noqa
from pages_shop import crumbs_ld

def prose(html):
    return '<div class="prose">%s</div>' % html


def section(inner, cls='', label='', container=True):
    lab = (' aria-label="%s"' % e(label)) if label else ''
    body = '<div class="container">%s</div>' % inner if container else inner
    return '<section class="section %s"%s>%s</section>' % (cls, lab, body)


def media_frame(img, alt, ratio='ratio-4x5', caption=''):
    return '<figure><div class="media-frame %s">%s</div>%s</figure>' % (
        ratio, pin_img(img, alt), ('<figcaption class="img-caption">%s</figcaption>' % e(caption)) if caption else '')


def value_card(ic, title, text):
    return '<div class="value-card"><span class="value-card__icon">%s</span><h3>%s</h3><p>%s</p></div>' % (
        icon(ic), e(title), e(text))


def step_card(n, ic, title, text, wide=False):
    return ('<article class="step-card%s"><span class="step-card__num">%s</span><span class="step-card__icon">%s</span>'
            '<h3>%s</h3><p>%s</p></article>') % (' step-card--wide' if wide else '', fa(n), icon(ic), e(title), e(text))


# ---------------------------------------------------------------------------
def about_page():
    route = 'about'
    body = page_hero(
        'درباره نمد و کاوینیک',
        'نمد نام تجاری کاوینیک است؛ مجموعه‌ای تهرانی که طراحی، برش و دوخت پوشاک مردانه را از سال‌ها پیش ادامه می‌دهد و '
        'امروز کالکشن آنلاین خود را در اختیار شما قرار می‌دهد.',
        [('خانه', ''), ('درباره ما', None)],
        meta=[('pin', 'تهران، سهروردی'), ('scissors', 'طراحی و دوخت داخلی'), ('shield', 'کنترل کیفیت مرحله‌ای')])
    body += section(
        '<div class="two-col two-col--center"><div>%s<div class="mt-24" style="display:flex;gap:10px;flex-wrap:wrap">'
        '<a class="btn btn--primary" href="%s">معرفی شرکت کاوینیک%s</a><a class="btn btn--outline" href="%s">خط تولید نمد</a></div></div>'
        '<div>%s</div></div>' % (
            prose(
                '<h2>از یک کارگاه کوچک تا کمد لباس شما</h2>'
                '<p>کاوینیک کار خود را با تولید پوشاک مردانه در کارگاهی کوچک در تهران آغاز کرد. از همان روزهای اول یک اصل ساده '
                'داشتیم: لباسی که خودمان نمی‌پوشیدیم، به مشتری نمی‌فروشیم. همین اصل باعث شد تمرکز ما روی سه چیز باشد؛ '
                'پارچه مناسب، الگوی درست و دوخت تمیز.</p>'
                '<p>نمد همان کارگاه است که امروز به یک فروشگاه آنلاین تبدیل شده. محصولات ما در ۱۱ دسته‌بندی از کت‌وشلوار و ست‌های '
                'مجلسی تا پیراهن، شلوار، کفش و بافت عرضه می‌شوند و همه آن‌ها پیش از ارسال بازبینی می‌شوند.</p>'
                '<h3>نام «نمد» از کجا آمده است؟</h3>'
                '<p>نمد پارچه‌ای سنتی و مقاوم است که با صبر و دقت ساخته می‌شود. ما این نام را انتخاب کردیم چون می‌خواهیم '
                'لباس‌هایمان مثل نمد، ساده، بادوام و قابل‌اعتماد باشند؛ لباس‌هایی که سال‌ها در کمد می‌مانند و هر بار پوشیدنشان '
                'حس خوبی بدهد.</p>'),
            url('about/company-introduction'), arrow_left(), url('about/production-line'),
            media_frame('p-029.webp', 'کارگاه تولید پوشاک نمد و کاوینیک در تهران', 'ratio-4x5',
                        'بخشی از کارگاه دوخت کاوینیک در تهران')) +
        '<div class="stat-band mt-32">'
        '<div class="stat-band__item"><strong>۱۱</strong><span>دسته‌بندی محصول</span></div>'
        '<div class="stat-band__item"><strong>۲۹</strong><span>محصول فعال در کالکشن</span></div>'
        '<div class="stat-band__item"><strong>۷</strong><span>روز مهلت تعویض سایز</span></div>'
        '<div class="stat-band__item"><strong>۱۰۰<small>٪</small></strong><span>دوخت تهران</span></div>'
        '</div>', cls='section--paper')
    body += section(
        section_head('ارزش‌های ما', 'چهار اصلی که <span>کنار نمی‌گذاریم</span>', center=True) +
        '<div class="value-grid value-grid--4">' +
        value_card('scissors', 'دوخت تهران', 'طراحی، برش و دوخت محصولات در کارگاه خودمان انجام می‌شود؛ نه واسطه، نه تولید بی‌نام.') +
        value_card('shield', 'کنترل کیفیت واقعی', 'هر محصول پیش از بسته‌بندی از نظر دوخت، فرم، اتوکشی و سالم بودن دکمه‌ها بازبینی می‌شود.') +
        value_card('wallet', 'قیمت شفاف', 'قیمت‌ها نهایی و بدون هزینه پنهان است. تخفیف‌ها را هم صادقانه و روی قیمت واقعی اعمال می‌کنیم.') +
        value_card('heart', 'احترام به مشتری', 'پاسخ‌گویی صادقانه، مشاوره بی‌طرفانه و ۷ روز مهلت تعویض؛ حتی اگر فقط سلیقه‌تان عوض شده باشد.') +
        '</div>', cls='section--surface', label='ارزش‌های نمد')
    body += section(
        section_head('مسیر ما', 'چند ایستگاه از <span>مسیر کاوینیک</span>') +
        '<div class="timeline">'
        '<div class="timeline__item"><span class="timeline__num">۱</span><div><h3>آغاز کار در کارگاه کوچک</h3>'
        '<p>کاوینیک با تعداد محدودی چرخ خیاطی و تمرکز بر دوخت کت و شلوار مردانه کار خود را در تهران آغاز کرد.</p></div></div>'
        '<div class="timeline__item"><span class="timeline__num">۲</span><div><h3>تولد برند نمد</h3>'
        '<p>با افزایش تنوع محصولات، نام «نمد» برای کالکشن خرده‌فروشی انتخاب شد تا پوشاکی با کیفیت کارگاهی و قیمت منصفانه در دسترس باشد.</p></div></div>'
        '<div class="timeline__item"><span class="timeline__num">۳</span><div><h3>فروشگاه سهروردی</h3>'
        '<p>فروشگاه نمد در خیابان سهروردی تهران افتتاح شد تا امکان پرو حضوری، تحویل حضوری سفارش‌ها و آشنایی نزدیک با پارچه‌ها فراهم شود.</p></div></div>'
        '<div class="timeline__item"><span class="timeline__num">۴</span><div><h3>فروشگاه آنلاین و کالکشن ۱۴۰۵</h3>'
        '<p>امروز ۲۹ محصول در ۱۱ دسته‌بندی روی سایت عرضه می‌شود و سفارش‌های عمده و سازمانی هم پذیرفته می‌شوند.</p></div></div>'
        '</div>', cls='')
    body += cta_band('پوشاکی با امضای تهران را امتحان کنید',
                     'کالکشن کامل نمد را ببینید یا برای انتخاب سایز و ست کردن از کارشناسان ما کمک بگیرید.',
                     [('products', '', 'مشاهده محصولات', 'btn btn--gold', True),
                      ('consultation', '', 'مشاوره استایل', 'btn btn--ghost-light', False)])
    return dict(route=route, page='about', active='about', title='درباره ما | نمد و کاوینیک',
                desc='درباره نمد، برند پوشاک مردانه کاوینیک با دوخت تهران؛ ارزش‌ها، مسیر شکل‌گیری و فروشگاه سهروردی.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('درباره ما', 'about')])])


def ceo_page():
    route = 'about/ceo-message'
    body = page_hero('پیام مدیرعامل', 'چرا دوخت خوب مهم است؟ نامه مدیرعامل کاوینیک به مشتریان نمد.',
                     [('خانه', ''), ('درباره ما', 'about'), ('پیام مدیرعامل', None)])
    body += section(
        '<div class="two-col"><div>%s</div><div>%s<div class="content-card mt-24"><h2>سه تعهد مدیرعامل</h2>'
        '<ul class="mt-16" style="display:flex;flex-direction:column;gap:10px">'
        '<li>%s استفاده از پارچه‌ای که خودمان با آن لباس می‌دوزیم.</li>'
        '<li>%s اعلام صادقانه موجودی و قیمت، بدون تخفیف‌های ساختگی.</li>'
        '<li>%s پاسخ‌گویی به همه پیام‌ها و درخواست‌های پس از فروش.</li></ul></div></div></div>' % (
            prose(
                '<p>سلام؛ من به نمایندگی از همه کسانی که پشت چرخ‌های خیاطی کاوینیک کار می‌کنند، این پیام را می‌نویسم.</p>'
                '<p>وقتی اولین کت‌وشلوار را در کارگاه کوچک ما دوختیم، مهم‌ترین چیز برایمان این بود که روی تن مشتری درست بنشیند. '
                'سال‌ها بعد هنوز همان حساسیت را داریم. هر بار که محصولی به فروشگاه آنلاین اضافه می‌شود، از خودمان می‌پرسیم: '
                'آیا این لباس را با افتخار به دوستمان هدیه می‌دهیم؟</p>'
                '<h2>کیفیت دوخت، یک انتخاب نیست</h2>'
                '<p>در بازار پوشاک، راه‌های زیادی برای پایین آوردن قیمت وجود دارد؛ پارچه ارزان‌تر، دوخت سریع‌تر، حذف جزئیات. '
                'ما این راه‌ها را انتخاب نمی‌کنیم. چون می‌دانیم مشتری‌ای که یک بار لباس بی‌کیفیت بخرد، دیگر به برند برنمی‌گردد. '
                'برای ما مهم‌تر از فروش امروز، اعتماد سال‌های بعد است.</p>'
                '<blockquote>لباسی که با دقت دوخته شود، فقط تن را نمی‌پوشاند؛ اعتماد به نفس می‌دهد.</blockquote>'
                '<p>به همین دلیل در نمد، هم برای خرید اینترنتی و هم برای خرید حضوری، امکان مشاوره سایز داریم. اگر بین دو سایز '
                'تردید دارید، با ما تماس بگیرید تا با توجه به اندام و نوع استفاده، بهترین انتخاب را پیدا کنید.</p>'
                '<h2>از شما سپاسگزاریم</h2>'
                '<p>هر سفارش شما، ادامه کار کارگاه ما و خانواده‌هایی است که از دوخت و تولید پوشاک داخلی امرار معاش می‌کنند. '
                'از اعتماد شما سپاسگزاریم و قول می‌دهیم همین مسیر را با کیفیت و صداقت ادامه دهیم.</p>'),
            media_frame('p-033.webp', 'مدیرعامل کاوینیک در کارگاه تولید', 'ratio-3x4',
                        'مدیرعامل کاوینیک، در کنار تیم تولید تهران'),
            icon('check'), icon('check'), icon('check')),
        cls='section--paper')
    body += cta_band('سوالی درباره محصولات یا خرید عمده دارید؟',
                     'تیم فروش و پشتیبانی نمد آماده پاسخ‌گویی به شماست.',
                     [('contact', '', 'ارتباط با ما', 'btn btn--gold', True),
                      ('about/company-introduction', '', 'معرفی شرکت', 'btn btn--ghost-light', False)])
    return dict(route=route, page='about', active='about', title='پیام مدیرعامل | نمد',
                desc='پیام مدیرعامل کاوینیک به مشتریان نمد درباره کیفیت دوخت، صداقت در قیمت و تعهد به خدمات پس از فروش.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('درباره ما', 'about'), ('پیام مدیرعامل', route)])])


def company_page():
    route = 'about/company-introduction'
    body = page_hero('معرفی شرکت کاوینیک', 'کاوینیک، مالک برند نمد؛ طراحی و تولیدکننده پوشاک مردانه در تهران.',
                     [('خانه', ''), ('درباره ما', 'about'), ('معرفی شرکت', None)],
                     meta=[('box', 'تولیدکننده پوشاک'), ('pin', 'تهران'), ('shield', 'برند نمد')])
    body += section(
        '<div class="two-col two-col--center"><div>%s</div><div>%s</div></div>' % (
            media_frame('p-032.webp', 'بخش تولید و دوخت کاوینیک', 'ratio-4x3',
                        'سالن دوخت کاوینیک در تهران'),
            prose(
                '<h2>کاوینیک کیست؟</h2>'
                '<p>کاوینیک یک واحد طراحی و تولید پوشاک در تهران است که برند «نمد» را برای عرضه محصولات خود به بازار '
                'خرده‌فروشی انتخاب کرده است. تمرکز کاوینیک بر تولید لباس‌های مردانه با کیفیت دوخت قابل‌اتکا و قیمت منصفانه است.</p>'
                '<p>فعالیت‌های اصلی ما شامل طراحی و الگوسازی، انتخاب پارچه، برش، دوخت، کنترل کیفیت و بسته‌بندی است. '
                'بخشی از ظرفیت تولید کارگاه نیز به سفارش‌های عمده فروشگاه‌ها، مزون‌ها و سازمان‌ها اختصاص دارد.</p>'))
        + '<div class="info-grid mt-32">'
        '<div class="info-tile"><span>نام برند</span><strong>نمد</strong></div>'
        '<div class="info-tile"><span>شرکت تولیدکننده</span><strong>کاوینیک</strong></div>'
        '<div class="info-tile"><span>زمینه فعالیت</span><strong>طراحی و تولید پوشاک مردانه</strong></div>'
        '<div class="info-tile"><span>محل فعالیت</span><strong>تهران، خیابان سهروردی</strong></div>'
        '<div class="info-tile"><span>محصولات اصلی</span><strong>کت‌وشلوار، پیراهن، ست، شلوار، کفش و بافت</strong></div>'
        '<div class="info-tile"><span>نشانی فروشگاه</span><strong>سهروردی، کوچه فرهاد، پلاک ۴</strong></div>'
        '</div>'
        + '<div class="prose mt-32"><h2>چه چیزی ما را متفاوت می‌کند؟</h2>'
        '<ul><li><strong>حضور مستقیم تولیدکننده:</strong> شما با خود کارگاه تولیدی در ارتباط هستید، نه چند واسطه.</li>'
        '<li><strong>تنوع کالکشن:</strong> از کت‌وشلوار مجلسی و دامادی تا ست‌های روزمره و کفش.</li>'
        '<li><strong>امکان سفارش عمده:</strong> تخفیف پلکانی برای فروشگاه‌ها و مزون‌ها.</li>'
        '<li><strong>پشتیبانی پس از فروش:</strong> گارانتی دوخت، تعمیر و تعویض سایز.</li></ul></div>',
        cls='section--paper')
    body += cta_band('می‌خواهید با کاوینیک همکاری کنید؟',
                     'برای سفارش عمده، همکاری با مزون‌ها یا تولید اختصاصی با ما تماس بگیرید.',
                     [('BulkPurchase', '', 'درخواست خرید عمده', 'btn btn--gold', True),
                      ('contact', '', 'ارتباط با ما', 'btn btn--ghost-light', False)])
    return dict(route=route, page='about', active='about', title='معرفی شرکت کاوینیک | نمد',
                desc='معرفی شرکت کاوینیک، تولیدکننده پوشاک مردانه و مالک برند نمد؛ زمینه فعالیت، محصولات و نشانی در تهران.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('درباره ما', 'about'), ('معرفی شرکت', route)])])


def production_page():
    route = 'about/production-line'
    steps = [
        ('grid', 'طراحی و الگوسازی', 'هر محصول با بررسی استایل‌های به‌روز و نیاز مشتری آغاز می‌شود. الگوها روی کاغذ برش می‌خورند و پیش از تولید اصلی، یک نمونه دوخته می‌شود.'),
        ('box', 'انتخاب پارچه و ملزومات', 'پارچه‌ها از تأمین‌کنندگان معتبر انتخاب می‌شوند و از نظر رنگ‌بندی، شست‌وشوپذیری و تنفس‌پذیری آزمایش می‌شوند. دکمه و زیپ هم متناسب با همان پارچه انتخاب می‌شود.'),
        ('scissors', 'برش', 'لایه‌های پارچه روی میزهای برش پهن می‌شوند و قطعات با دقت و مطابق الگو برش می‌خورند تا قطعات یک سایز کاملاً هم‌اندازه باشند.'),
        ('refresh', 'دوخت', 'دوخت با چرخ‌های صنعتی و توسط خیاطان باتجربه انجام می‌شود. درزهای حساس مانند سرشانه، یقه و آستین دوخت مضاعف دارند.'),
        ('shield', 'کنترل کیفیت', 'هر قطعه پس از دوخت از نظر پیوستگی درزها، صافی دوخت، جای دکمه‌ها و فرم کلی بازبینی می‌شود. محصولات دارای ایراد به مرحله اصلاح برمی‌گردند.'),
        ('check', 'اتوکشی و بسته‌بندی', 'لباس‌ها اتوکشی می‌شوند، روی آن‌ها برچسب سایز و شناسنامه محصول قرار می‌گیرد و در بسته‌بندی مناسب ارسال بسته‌بندی می‌شوند.'),
    ]
    body = page_hero('خط تولید نمد', 'چطور یک لباس نمد از ایده تا بسته‌بندی شما می‌رسد؟ نگاهی به شش مرحله تولید در کارگاه کاوینیک.',
                     [('خانه', ''), ('درباره ما', 'about'), ('خط تولید', None)],
                     meta=[('scissors', 'دوخت داخلی'), ('shield', 'کنترل کیفیت مرحله‌ای')])
    body += section(
        '<div class="two-col two-col--center mb-24"><div>%s</div><div>%s</div></div>' % (
            prose('<h2>تولید زیر یک سقف</h2><p>در نمد، محصول از کارگاه واسطه خریداری نمی‌شود. طراحی، برش، دوخت و کنترل کیفیت '
                  'همه در مجموعه کاوینیک انجام می‌شود و همین موضوع باعث می‌شود کیفیت هر مرحله قابل پیگیری باشد.</p>'
                  '<p>در ادامه، شش مرحله‌ای که هر محصول نمد پیش از رسیدن به دست شما طی می‌کند را می‌بینید.</p>'),
            media_frame('p-031.webp', 'جزئیات دوخت و چرخ خیاطی صنعتی در کارگاه نمد', 'ratio-4x3',
                        'دوخت با چرخ صنعتی در کارگاه کاوینیک')),
        cls='section--paper')
    body += section('<div class="steps-grid">%s</div>' % ''.join(
        step_card(i + 1, ic, t, d, wide=(i == 5)) for i, (ic, t, d) in enumerate(steps)), cls='')
    body += cta_band('کیفیت دوخت را در محصولات ما ببینید',
                     'کالکشن فعال نمد را مرور کنید یا اگر سوال فنی درباره پارچه و دوخت دارید از ما بپرسید.',
                     [('products', '', 'مشاهده محصولات', 'btn btn--gold', True),
                      ('consultation', '', 'پرسش و مشاوره', 'btn btn--ghost-light', False)])
    return dict(route=route, page='about', active='about', title='خط تولید نمد | مراحل دوخت در کاوینیک',
                desc='مراحل تولید محصولات نمد در کارگاه کاوینیک: طراحی و الگوسازی، انتخاب پارچه، برش، دوخت، کنترل کیفیت و بسته‌بندی.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('درباره ما', 'about'), ('خط تولید', route)])])


# ---------------------------------------------------------------------------
def after_sales_page():
    route = 'AfterSalesService'
    body = page_hero('خدمات پس از فروش',
                     'شناسه گارانتی محصول خود را وارد کنید تا وضعیت پوشش دوخت و پارچه را ببینید. در صورت نیاز، درخواست تعمیر یا اصلاح سایز ثبت کنید.',
                     [('خانه', ''), ('خدمات پس از فروش', None)],
                     meta=[('shield', 'گارانتی دوخت و پارچه'), ('refresh', 'اصلاح سایز'), ('phone', 'پشتیبانی تلفنی')])
    chips = ''.join('<button class="serial-chip" type="button" data-serial-chip="%s">%s</button>' % (c, c) for c in
                    ('NM-1403-0451', 'NM-1404-1027', 'NM-1402-0098'))
    lookup_html = (
        '<div class="lookup-card"><h2 class="section-title" style="font-size:clamp(1.3rem,2.2vw,1.7rem)">استعلام گارانتی محصول</h2>'
        '<p class="section-lead mb-24">شناسه گارانتی روی کارت ارسالی داخل بسته یا پشت فاکتور درج شده است.</p>'
        '<form class="lookup-form" id="serialForm" novalidate>'
        '<div class="field" style="grid-column:span 2"><label for="serialInput">شناسه گارانتی</label>'
        '<input class="input" id="serialInput" type="text" placeholder="NM-1403-0451" dir="ltr" autocomplete="off"></div>'
        '<button class="btn btn--primary" type="submit">%s استعلام گارانتی</button></form>'
        '<div class="serial-chips"><span class="kicker-note" style="margin-inline-end:6px">نمونه‌های نمایشی:</span>%s</div>'
        '<div class="lookup-result" id="serialResult" aria-live="polite"></div></div>'
    ) % (icon('shield'), chips) + demo_banner(
        'سامانه استعلام گارانتی نمایشی است؛ برای بررسی واقعی، کارت گارانتی محصول را با پشتیبانی هماهنگ کنید.')
    body += section(lookup_html, cls='section--paper')
    body += section(
        section_head('خدمات گارانتی', 'چه چیزهایی را <span>پوشش می‌دهیم؟</span>') +
        '<div class="value-grid">' +
        value_card('scissors', 'اصلاح سایز رایگان', 'در طول دوره گارانتی، یک بار اصلاح سایز جزئی (مانند کوتاه کردن آستین یا جمع کردن کمر) رایگان انجام می‌شود.') +
        value_card('refresh', 'تعمیر دکمه و درز', 'اگر در اثر دوخت، درز یا دکمه‌ای باز شود، تعمیر آن در دوره گارانتی بدون هزینه است.') +
        value_card('info', 'مشاوره نگهداری', 'برای شست‌وشو، اتوکشی و نگهداری صحیح پارچه‌های پشمی، کتان و لینن از کارشناسان ما راهنمایی بگیرید.') +
        '</div>' +
        '<div class="prose mt-32"><h2>شرایط استفاده از گارانتی</h2>'
        '<ul><li>ارائه شناسه گارانتی یا فاکتور خرید.</li>'
        '<li>آسیب‌های ناشی از دوخت و کیفیت پارچه مشمول گارانتی است؛ پارگی، سوختگی و تغییر رنگ ناشی از شست‌وشوی غیراصولی مشمول نیست.</li>'
        '<li>برای ثبت درخواست، از طریق صفحه مشاوره یا تماس تلفنی با پشتیبانی نمد اقدام کنید.</li></ul></div>',
        cls='')
    body += cta_band('درخواست تعمیر یا اصلاح سایز دارید؟',
                     'تیم پشتیبانی نمد درخواست شما را ثبت می‌کند و زمان تحویل را هماهنگ می‌کند.',
                     [('consultation', '', 'ثبت درخواست', 'btn btn--gold', True),
                      ('contact', '', 'تماس با پشتیبانی', 'btn btn--ghost-light', False)])
    return dict(route=route, page='after-sales', active='', title='خدمات پس از فروش و استعلام گارانتی | نمد',
                desc='استعلام گارانتی محصولات نمد، شرایط گارانتی دوخت و پارچه، اصلاح سایز رایگان و خدمات تعمیر پس از فروش.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('خدمات پس از فروش', route)])])


def bulk_page():
    route = 'BulkPurchase'
    cards = [p for p in PRODUCTS if is_in_stock(p)]
    opts = '<option value="">انتخاب محصول</option>' + ''.join(
        '<option value="%d">%s · %s</option>' % (p['id'], e(p['name']), toman(p['price'])) for p in cards)
    builder = (
        '<div class="panel"><div class="panel__head"><h2>سبد خرید عمده</h2>'
        '<span class="kicker-note">حداکثر ۵۰۰ عدد از هر محصول</span></div>'
        '<form class="bulk-builder" id="bulkForm">'
        '<div class="field"><label for="bulkProduct">محصول</label><select class="select" id="bulkProduct">%s</select></div>'
        '<div class="field"><label for="bulkQty">تعداد</label><input class="input" id="bulkQty" type="text" inputmode="numeric" placeholder="مثلاً ۱۰"></div>'
        '<button class="btn btn--primary" type="submit">%s افزودن</button></form>'
        '<div class="empty-state mt-24" id="bulkEmpty"><h3>سبد عمده خالی است</h3>'
        '<p>محصول و تعداد را انتخاب کنید تا تخفیف پلکانی به‌صورت خودکار محاسبه شود.</p></div>'
        '<div class="table-wrap mt-24" id="bulkTableWrap" hidden><table class="data-table"><thead><tr>'
        '<th>محصول</th><th>قیمت واحد</th><th>تعداد</th><th>جمع</th><th>حذف</th></tr></thead>'
        '<tbody id="bulkTableBody"></tbody></table></div></div>'
        '<div class="panel" data-form-scope><div class="panel__head"><h2>ثبت درخواست خرید عمده</h2></div>'
        '<form id="bulkRequestForm" data-demo-form data-hide-on-success>'
        '<input type="hidden" id="bulkSummaryField" name="summary">'
        '<div class="form-grid">'
        '<div class="field"><label for="brName">نام و نام خانوادگی <span class="req">*</span></label>'
        '<input class="input" id="brName" type="text" required autocomplete="name"></div>'
        '<div class="field"><label for="brPhone">شماره تماس <span class="req">*</span></label>'
        '<input class="input phone-input" id="brPhone" type="tel" inputmode="numeric" required autocomplete="tel" placeholder="۰۹۱۲..."></div>'
        '<div class="field"><label for="brBusiness">نام فروشگاه یا شرکت</label>'
        '<input class="input" id="brBusiness" type="text" autocomplete="organization"></div>'
        '<div class="field"><label for="brCity">شهر <span class="req">*</span></label>'
        '<input class="input" id="brCity" type="text" required></div>'
        '<div class="field field--full"><label for="brNote">توضیحات سفارش</label>'
        '<textarea class="textarea" id="brNote" rows="3" placeholder="سایزبندی، رنگ‌ها، زمان تحویل مورد نظر و هر نکته دیگر"></textarea></div>'
        '</div><div class="mt-24"><button class="btn btn--primary btn--lg" type="submit">ارسال درخواست خرید عمده</button></div></form>%s</div>'
    ) % (opts, icon('plus'), form_success('درخواست خرید عمده شما ثبت شد. کارشناس فروش عمده نمد در اولین فرصت کاری با شما تماس می‌گیرد.'))
    aside = (
        '<aside class="panel" aria-label="خلاصه سفارش عمده"><h2>خلاصه سفارش عمده</h2>'
        '<div class="summary-line"><span>تعداد کل</span><strong id="bulkTotalQty">۰ عدد</strong></div>'
        '<div class="summary-line"><span>جمع پیش از تخفیف</span><strong id="bulkRawTotal">۰ تومان</strong></div>'
        '<div class="summary-line summary-line--discount"><span>تخفیف عمده</span><strong id="bulkDiscount">بدون تخفیف</strong></div>'
        '<div class="summary-line summary-line--total"><span>مبلغ نهایی</span><strong id="bulkTotal">۰ تومان</strong></div>'
        '<div class="bulk-summary__tier">'
        '<div class="tier-row" data-tier-min="10"><span>از ۱۰ عدد</span><strong>۸٪ تخفیف</strong></div>'
        '<div class="tier-row" data-tier-min="25"><span>از ۲۵ عدد</span><strong>۱۲٪ تخفیف</strong></div>'
        '<div class="tier-row" data-tier-min="50"><span>از ۵۰ عدد</span><strong>۱۸٪ تخفیف</strong></div></div>'
        '<p class="kicker-note" id="bulkTierNote" aria-live="polite">سبد عمده هنوز خالی است.</p>'
        '<p class="mt-16" style="font-size:.82rem;line-height:1.9">تخفیف‌ها روی همه محصولات موجود اعمال می‌شود و سقف تخفیف '
        'برای سفارش‌های سازمانی در تماس تلفنی قابل مذاکره است.</p></aside>'
    )
    body = page_hero('خرید عمده و همکاری با نمد',
                     'فروشگاه‌ها، مزون‌ها و سازمان‌ها می‌توانند محصولات نمد را با تخفیف پلکانی تا ۱۸٪ و شرایط ارسال اختصاصی سفارش دهند.',
                     [('خانه', ''), ('خرید عمده', None)],
                     meta=[('box', 'تخفیف پلکانی تا ۱۸٪'), ('truck', 'ارسال سراسری'), ('phone', 'پشتیبانی اختصاصی')])
    body += (
        '<div class="cart-page" style="padding-top:0"><div class="container"><div class="bulk-layout">'
        '<div style="display:flex;flex-direction:column;gap:20px">%s</div>%s</div>'
        '<div class="mt-32">%s</div>'
        '<div class="value-grid mt-32">'
        '%s%s%s</div></div></div>'
    ) % (builder, aside, demo_banner('قیمت‌ها نمایشی است و سبد عمده در مرورگر شما ذخیره می‌شود؛ ارسال فرم نیز نمایشی است.'),
         value_card('grid', 'تنوع کامل کالکشن', 'دسترسی به همه ۲۹ محصول در ۱۱ دسته‌بندی؛ از کت‌وشلوار و ست تا پیراهن، شلوار، کفش و بافت.'),
         value_card('wallet', 'قیمت رقابتی', 'خرید مستقیم از تولیدکننده یعنی حذف واسطه‌ها و حاشیه سود مناسب برای فروشگاه شما.'),
         value_card('truck', 'ارسال سازمانی', 'بسته‌بندی عمده، امکان ارسال با باربری یا پست پیشتاز و هماهنگی زمان تحویل.'))
    body += cta_band('برای سفارش‌های سازمانی یا تولید اختصاصی صحبت کنیم؟',
                     'تیم فروش عمده نمد آماده بررسی نیاز شما و ارائه پیشنهاد قیمت ویژه است.',
                     [('contact', '', 'تماس با فروش عمده', 'btn btn--gold', True),
                      ('consultation', '', 'ثبت درخواست مشاوره', 'btn btn--ghost-light', False)])
    return dict(route=route, page='bulk', active='', title='خرید عمده و همکاری | نمد',
                desc='خرید عمده پوشاک مردانه از نمد با تخفیف پلکانی تا ۱۸٪ برای فروشگاه‌ها، مزون‌ها و سازمان‌ها؛ سبد خرید عمده آنلاین و ثبت درخواست.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('خرید عمده', route)])])


def consultation_page():
    route = 'consultation'
    topics = ['مشاوره انتخاب سایز', 'انتخاب کت‌وشلوار مجلسی', 'ست اداری و محل کار', 'ست کردن رنگ و پارچه', 'سفارش خاص و اصلاح سایز', 'پیگیری گارانتی و تعمیر']
    opts = ''.join('<option value="%s">%s</option>' % (e(t), e(t)) for t in topics)
    body = page_hero('مشاوره استایل و سایز', 'در انتخاب سایز، رنگ و ست کردن لباس تردید دارید؟ فرم زیر را پر کنید تا کارشناسان نمد رایگان راهنمایی‌تان کنند.',
                     [('خانه', ''), ('مشاوره استایل', None)],
                     meta=[('user', 'مشاوره رایگان'), ('clock', 'پاسخ در ساعات کاری'), ('phone', 'پیگیری تلفنی')])
    form = (
        '<div class="content-card" data-form-scope><h2>فرم درخواست مشاوره</h2>'
        '<p class="muted mb-24">هرچه درباره قد، وزن، سایز معمول و مناسبتی که برایش لباس می‌خواهید بنویسید، پیشنهاد دقیق‌تری می‌گیرید.</p>'
        '<form data-demo-form data-hide-on-success>'
        '<div class="form-grid">'
        '<div class="field"><label for="csName">نام و نام خانوادگی <span class="req">*</span></label>'
        '<input class="input" id="csName" type="text" required autocomplete="name"></div>'
        '<div class="field"><label for="csPhone">شماره موبایل <span class="req">*</span></label>'
        '<input class="input phone-input" id="csPhone" type="tel" inputmode="numeric" required autocomplete="tel" placeholder="۰۹۱۲..."></div>'
        '<div class="field field--full"><label for="csTopic">موضوع مشاوره</label><select class="select" id="csTopic">%s</select></div>'
        '<div class="field field--full"><label for="csMsg">توضیحات <span class="req">*</span></label>'
        '<textarea class="textarea" id="csMsg" rows="5" required placeholder="مثلاً: برای مراسم عروسی خواهرم کت‌وشلوار می‌خواهم؛ قد ۱۸۰، وزن ۸۰ کیلو..."></textarea></div>'
        '</div><div class="mt-24"><button class="btn btn--primary btn--lg" type="submit">ارسال درخواست مشاوره</button></div></form>%s</div>'
    ) % (opts, form_success('درخواست مشاوره شما ثبت شد. کارشناسان نمد در ساعات کاری با شما تماس می‌گیرند.'))
    aside = (
        '<div style="display:flex;flex-direction:column;gap:18px">'
        '<div class="content-card"><h2>راه‌های سریع‌تر</h2>'
        '<p class="mt-16">اگر عجله دارید، مستقیم تماس بگیرید یا در واتساپ پیام دهید.</p>'
        '<div class="mt-16" style="display:flex;flex-direction:column;gap:8px">'
        '<a class="link-more" href="tel:+98215588747">%s پشتیبانی: %s</a>'
        '<a class="link-more" href="tel:+989125551122">%s همراه و واتساپ: %s</a>'
        '<a class="link-more" href="%s">%s راهنمای سایز</a></div></div>'
        '<div class="content-card"><h2>ساعات پاسخ‌گویی</h2>'
        '<p class="mt-16">شنبه تا چهارشنبه: ۱۰ تا ۱۹<br>پنجشنبه: ۱۰ تا ۱۴<br>جمعه: تعطیل</p></div>'
        '<div class="content-card"><h2>قبل از تماس بخوانید</h2>'
        '<p class="mt-16">راهنمای سایز نمد و صفحه سوالات متداول پاسخ بسیاری از پرسش‌ها را می‌دهد.</p>'
        '<div class="mt-16">%s</div></div>'
        '</div>'
    ) % (icon('phone'), PHONES['support1'][0], icon('phone'), PHONES['mobile'][0], url('guid'), icon('ruler'),
         link_more('faq', 'سوالات متداول'))
    body += '<div class="cart-page" style="padding-top:0"><div class="container"><div class="two-col">%s%s</div></div></div>' % (form, aside)
    return dict(route=route, page='consultation', active='', title='مشاوره استایل و انتخاب سایز | نمد',
                desc='درخواست مشاوره رایگان استایل و سایز از کارشناسان نمد برای انتخاب کت‌وشلوار، ست مردانه و اصلاح سایز.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('مشاوره استایل', route)])])


def contact_page():
    route = 'contact'
    svg = (
        '<svg viewBox="0 0 800 330" preserveAspectRatio="xMidYMid slice" role="img" aria-label="نقشه شماتیک موقعیت فروشگاه نمد در خیابان سهروردی تهران">'
        '<rect width="800" height="330" fill="#e9ede8"/>'
        '<rect x="560" y="30" width="150" height="90" rx="8" fill="#d6e4d8"/>'
        '<rect x="70" y="200" width="140" height="90" rx="8" fill="#d6e4d8"/>'
        '<rect x="640" y="210" width="120" height="80" rx="6" fill="#dfe6e0"/>'
        '<g fill="#f4f2ee">'
        '<rect x="40" y="40" width="90" height="60" rx="4"/><rect x="150" y="36" width="120" height="70" rx="4"/>'
        '<rect x="300" y="34" width="90" height="64" rx="4"/><rect x="410" y="40" width="100" height="58" rx="4"/>'
        '<rect x="230" y="130" width="100" height="70" rx="4"/><rect x="360" y="122" width="82" height="76" rx="4"/>'
        '<rect x="480" y="128" width="96" height="66" rx="4"/><rect x="630" y="120" width="90" height="60" rx="4"/>'
        '<rect x="80" y="120" width="80" height="56" rx="4"/>'
        '</g>'
        '<g stroke="#ffffff" stroke-linecap="round" fill="none">'
        '<path d="M0 112 H800" stroke-width="26"/>'
        '<path d="M0 223 H800" stroke-width="20"/>'
        '<path d="M262 0 V330" stroke-width="18"/>'
        '<path d="M602 0 V330" stroke-width="16"/>'
        '<path d="M80 112 V330" stroke-width="10"/><path d="M460 112 V223" stroke-width="9"/>'
        '</g>'
        '<g stroke="#d3dad5" stroke-width="1.2" stroke-dasharray="10 10" fill="none">'
        '<path d="M0 112 H800"/><path d="M0 223 H800"/><path d="M262 0 V330"/><path d="M602 0 V330"/>'
        '</g>'
        '<text x="330" y="104" font-size="14" fill="#6b7b76" font-family="inherit">خیابان سهروردی</text>'
        '<text x="90" y="215" font-size="12" fill="#7e8c87" font-family="inherit">خیابان بهشتی</text>'
        '<text x="270" y="310" font-size="12" fill="#7e8c87" font-family="inherit">خیابان مفتح</text>'
        '<text x="340" y="180" font-size="12" fill="#6b7b76" font-family="inherit">کوچه فرهاد</text>'
        '<circle cx="376" cy="146" r="4" fill="#D6BA78"/>'
        '</svg>'
    )
    cards = [
        ('pin', 'نشانی فروشگاه', ADDRESS + '<br>تحویل حضوری سفارش‌های آنلاین در همین نشانی انجام می‌شود.', None),
        ('phone', 'تلفن‌های تماس', 'پشتیبانی: <a href="tel:+98215588747">%s</a> و <a href="tel:+98215552214">%s</a><br>فروش و عمده: <a href="tel:+982191004606">%s</a><br>همراه و واتساپ: <a href="tel:+989125551122">%s</a>' % (
            PHONES['support1'][0], PHONES['support2'][0], PHONES['sales'][0], PHONES['mobile'][0]), None),
        ('mail', 'ایمیل و شبکه‌های اجتماعی', 'ایمیل: <a href="mailto:%s">%s</a><br>در اینستاگرام، تلگرام و واتساپ با نام نمد در کنار شماییم.' % (EMAIL, EMAIL), None),
        ('clock', 'ساعات کاری فروشگاه', 'شنبه تا چهارشنبه: ۱۰ تا ۲۰<br>پنجشنبه: ۱۰ تا ۱۴<br>جمعه: تعطیل', None),
        ('truck', 'پشتیبانی سفارش‌ها', 'پیگیری سفارش، هماهنگی ارسال و مرجوعی از طریق تلفن پشتیبانی یا صفحه تماس با ما.', None),
        ('box', 'خرید عمده و همکاری', 'برای همکاری با مزون‌ها و فروشگاه‌ها فرم خرید عمده را پر کنید یا با شماره فروش تماس بگیرید.', None),
    ]
    cards_html = ''.join(
        '<div class="contact-card"><span class="contact-card__icon">%s</span><h3>%s</h3>%s</div>' % (
            icon(ic), e(t), '<p>%s</p>' % body_t if '<a ' in body_t or '<br>' in body_t else '<p>%s</p>' % e(body_t))
        for ic, t, body_t, _ in cards)
    body = page_hero('ارتباط با ما', 'برای سفارش، پیگیری، مشاوره یا همکاری با نمد از راه‌های زیر با ما در تماس باشید.',
                     [('خانه', ''), ('ارتباط با ما', None)],
                     meta=[('pin', 'تهران، سهروردی، کوچه فرهاد، پلاک ۴'), ('clock', 'شنبه تا پنجشنبه')])
    body += section(
        '<div class="contact-grid">%s</div>'
        '<div class="map-card"><div class="map-card__canvas">%s'
        '<div class="map-pin"><span class="map-pin__bubble">فروشگاه نمد</span><span class="map-pin__dot"></span></div></div>'
        '<div class="map-card__bar"><div><strong>فروشگاه نمد، سهروردی</strong><span>%s</span></div>'
        '<a class="btn btn--outline btn--sm" href="%s" target="_blank" rel="noopener noreferrer">مسیریابی روی نقشه%s</a></div></div>' % (
            cards_html, svg, e(ADDRESS), OSM_URL, arrow_left()),
        cls='section--paper')
    body += section(
        '<div class="two-col"><div class="content-card" data-form-scope><h2>ارسال پیام به نمد</h2>'
        '<p class="muted mb-24">فرم زیر نمایشی است؛ پیام شما جایی ارسال نمی‌شود. برای تماس فوری از تلفن‌های بالا استفاده کنید.</p>'
        '<form data-demo-form data-hide-on-success><div class="form-grid">'
        '<div class="field"><label for="ctName">نام و نام خانوادگی <span class="req">*</span></label>'
        '<input class="input" id="ctName" type="text" required autocomplete="name"></div>'
        '<div class="field"><label for="ctPhone">شماره تماس <span class="req">*</span></label>'
        '<input class="input phone-input" id="ctPhone" type="tel" inputmode="numeric" required autocomplete="tel" placeholder="۰۹۱۲..."></div>'
        '<div class="field field--full"><label for="ctSubject">موضوع</label><select class="select" id="ctSubject">'
        '<option>پیگیری سفارش</option><option>مشاوره خرید</option><option>خدمات پس از فروش</option><option>خرید عمده و همکاری</option><option>انتقاد و پیشنهاد</option></select></div>'
        '<div class="field field--full"><label for="ctMsg">متن پیام <span class="req">*</span></label>'
        '<textarea class="textarea" id="ctMsg" rows="5" required></textarea></div></div>'
        '<div class="mt-24"><button class="btn btn--primary btn--lg" type="submit">ارسال پیام</button></div></form>%s</div>'
        '<div><div class="content-card"><h2>پاسخ پرسش‌های رایج</h2>'
        '<p class="mt-16">پیش از تماس، شاید پاسخ سوال شما در صفحه‌های زیر باشد:</p>'
        '<div class="mt-24" style="display:flex;flex-direction:column;gap:12px">%s%s%s%s</div></div></div></div>' % (
            form_success('پیام شما ثبت شد. (نسخه نمایشی) در فروشگاه واقعی، تیم پشتیبانی در اولین فرصت پاسخ می‌دهد.'),
            link_more('faq', 'سوالات متداول'), link_more('guid', 'راهنمای خرید و سایز'),
            link_more('returncondition', 'شرایط مرجوعی و تعویض'), link_more('AfterSalesService', 'خدمات پس از فروش')),
        cls='')
    return dict(route=route, page='contact', active='', title='ارتباط با ما | نمد',
                desc='نشانی فروشگاه نمد در سهروردی، کوچه فرهاد، پلاک ۴؛ شماره‌های تماس پشتیبانی و فروش، ایمیل و ساعات کاری.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('ارتباط با ما', route)])])


def employment_page():
    route = 'employment'
    jobs = [
        ('scissors', 'خیاط صنعتی', 'مسلط به چرخ راسته‌دوز و مونتاژ کت‌وشلوار؛ حداقل دو سال سابقه کار در کارگاه تولیدی.'),
        ('shield', 'کارشناس کنترل کیفیت', 'بازبینی دوخت، اندازه‌ها و پارچه محصولات پیش از بسته‌بندی؛ دقیق، منظم و مسئولیت‌پذیر.'),
        ('user', 'کارشناس فروش آنلاین', 'پاسخ‌گویی به پیام‌ها و تماس‌های مشتریان، مشاوره سایز و پیگیری سفارش‌ها؛ خوش‌برخورد و صبور.'),
        ('grid', 'طراح الگو و پارچه', 'آشنایی با نرم‌افزارهای الگوسازی و علاقه به پوشاک مردانه؛ توانایی طراحی کالکشن فصلی.'),
    ]
    jobs_html = ''.join(
        '<div class="value-card"><span class="value-card__icon">%s</span><h3>%s</h3><p>%s</p>'
        '<p style="margin-top:10px;color:var(--green);font-weight:700;font-size:.82rem">نوع همکاری: تمام‌وقت، تهران</p></div>' % (
            icon(ic), e(t), e(d)) for ic, t, d in jobs)
    opts = ''.join('<option>%s</option>' % e(j[1]) for j in jobs) + '<option>سایر موقعیت‌ها</option>'
    body = page_hero('فرصت‌های شغلی در نمد', 'به تیم کاوینیک بپیوندید؛ ما به دنبال افرادی هستیم که به کیفیت دوخت و رضایت مشتری اهمیت می‌دهند.',
                     [('خانه', ''), ('فرصت‌های شغلی', None)],
                     meta=[('user', 'محیط کاری کارگاهی'), ('pin', 'تهران'), ('star', 'رشد و آموزش')])
    body += section(
        section_head('موقعیت‌های فعال', 'در حال <span>جذب همکار</span> هستیم') +
        '<div class="value-grid value-grid--4">%s</div>' % jobs_html, cls='section--paper')
    body += section(
        '<div class="two-col"><div class="content-card" data-form-scope><h2>ارسال درخواست همکاری</h2>'
        '<p class="muted mb-24">فرم نمایشی است و اطلاعات جایی ارسال نمی‌شود.</p>'
        '<form data-demo-form data-hide-on-success><div class="form-grid">'
        '<div class="field"><label for="emName">نام و نام خانوادگی <span class="req">*</span></label>'
        '<input class="input" id="emName" type="text" required autocomplete="name"></div>'
        '<div class="field"><label for="emPhone">شماره موبایل <span class="req">*</span></label>'
        '<input class="input phone-input" id="emPhone" type="tel" inputmode="numeric" required autocomplete="tel"></div>'
        '<div class="field field--full"><label for="emJob">موقعیت مورد نظر</label><select class="select" id="emJob">%s</select></div>'
        '<div class="field field--full"><label for="emBio">معرفی کوتاه و سوابق <span class="req">*</span></label>'
        '<textarea class="textarea" id="emBio" rows="4" required placeholder="سوابق کاری، مهارت‌ها و دلیل علاقه‌مندی به همکاری با نمد"></textarea></div>'
        '<div class="field field--full"><label for="emResume">رزومه (اختیاری)</label>'
        '<div class="dropzone">%s<input type="file" id="emResume" accept=".pdf,.doc,.docx,.jpg,.png">'
        '<strong>فایل رزومه را اینجا رها کنید یا انتخاب کنید</strong><span>فرمت‌های PDF، Word یا تصویر</span>'
        '<span class="dropzone__file" hidden></span></div></div>'
        '</div><div class="mt-24"><button class="btn btn--primary btn--lg" type="submit">ارسال درخواست</button></div></form>%s</div>'
        '<div><div class="content-card"><h2>مزایای همکاری با ما</h2>'
        '<div class="prose mt-16"><ul><li>محیط کاری واقعی در کارگاه تولید پوشاک و امکان یادگیری حرفه‌ای.</li>'
        '<li>پرداخت حقوق مطابق قانون کار و بیمه.</li>'
        '<li>تخفیف کارکنان برای خرید محصولات نمد.</li>'
        '<li>امکان رشد از موقعیت‌های اجرایی به سرپرستی خط تولید یا فروش.</li></ul></div>'
        '<p class="mt-16 muted" style="font-size:.84rem;line-height:1.9">اگر موقعیت مناسب فعلی را پیدا نکردید، باز هم می‌توانید '
        'رزومه خود را ارسال کنید؛ در فرصت‌های بعدی با شما تماس می‌گیریم.</p></div></div></div>' % (
            opts, icon('download'), form_success('درخواست همکاری شما ثبت شد. (نمایشی)')),
        cls='')
    return dict(route=route, page='employment', active='', title='فرصت‌های شغلی | همکاری با نمد',
                desc='فرصت‌های شغلی کاوینیک و نمد در تهران: خیاط صنعتی، کنترل کیفیت، کارشناس فروش آنلاین و طراح الگو.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('فرصت‌های شغلی', route)])])


def faq_page():
    route = 'faq'
    items = ''.join(accordion_item(q, '<p>%s</p>' % e(a), open=(i == 0)) for i, (q, a) in enumerate(FAQS))
    side = (
        '<aside class="faq-side"><h2>پاسخ‌تان را پیدا نکردید؟</h2>'
        '<p>راهنماها و صفحه‌های زیر معمولاً سریع‌تر به شما کمک می‌کنند. اگر باز هم سوالی بود، با پشتیبانی تماس بگیرید.</p>'
        '<div class="faq-side__links">'
        '<a href="%s">%s راهنمای خرید و سایز</a>'
        '<a href="%s">%s شرایط مرجوعی</a>'
        '<a href="%s">%s خدمات پس از فروش</a>'
        '<a href="%s">%s مشاوره استایل</a>'
        '<a href="%s">%s ارتباط با ما</a></div></aside>'
    ) % (url('guid'), icon('ruler'), url('returncondition'), icon('refresh'),
         url('AfterSalesService'), icon('shield'), url('consultation'), icon('user'), url('contact'), icon('phone'))
    body = page_hero('سوالات متداول', 'پاسخ پرسش‌های رایج درباره ارسال، سایزبندی، تعویض، پرداخت، گارانتی و خرید عمده.',
                     [('خانه', ''), ('سوالات متداول', None)],
                     meta=[('info', '۸ پرسش پرتکرار'), ('phone', 'پشتیبانی: %s' % PHONES['support1'][0])])
    body += '<section class="section section--tight"><div class="container"><div class="faq-layout"><div class="faq-list">%s</div>%s</div></div></section>' % (items, side)
    body += cta_band('هنوز سوالی دارید؟',
                     'کارشناسان نمد شنبه تا پنجشنبه پاسخ‌گوی شما هستند.',
                     [('contact', '', 'ارتباط با ما', 'btn btn--gold', True),
                      ('consultation', '', 'مشاوره استایل', 'btn btn--ghost-light', False)])
    faq_ld = {
        '@context': 'https://schema.org', '@type': 'FAQPage',
        'mainEntity': [{'@type': 'Question', 'name': q,
                        'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQS],
    }
    return dict(route=route, page='faq', active='', title='سوالات متداول | نمد',
                desc='پاسخ پرسش‌های پرتکرار درباره خرید آنلاین از نمد: ارسال، سایزبندی، تعویض و مرجوعی، پرداخت، گارانتی و خرید عمده.',
                body=body, jsonld=[faq_ld, crumbs_ld([('خانه', ''), ('سوالات متداول', route)])])


def guid_page():
    route = 'guid'
    steps = [
        ('grid', 'انتخاب محصول', 'از منوی دسته‌بندی‌ها یا صفحه همه محصولات، محصول مورد نظر را انتخاب کنید. با فیلتر رنگ، سایز و قیمت جستجو را دقیق‌تر کنید.'),
        ('ruler', 'انتخاب رنگ و سایز', 'در صفحه محصول، رنگ و سایز را مشخص کنید. اگر بین دو سایز تردید دارید، جدول سایز پایین این صفحه را ببینید یا از ما مشاوره بگیرید.'),
        ('bag', 'افزودن به سبد خرید', 'تعداد مورد نیاز را انتخاب و محصول را به سبد خرید اضافه کنید. می‌توانید چند محصول مختلف را همزمان در سبد داشته باشید.'),
        ('user', 'ورود و ثبت اطلاعات', 'در صفحه تسویه حساب، نام، شماره موبایل و نشانی دقیق پستی خود را وارد کنید. این اطلاعات فقط برای ارسال سفارش استفاده می‌شود.'),
        ('truck', 'انتخاب روش ارسال', 'پست پیشتاز برای سراسر ایران، پیک تهران برای تحویل سریع و تحویل حضوری از فروشگاه سهروردی. هزینه هر روش پیش از پرداخت نمایش داده می‌شود.'),
        ('lock', 'پرداخت امن', 'روش پرداخت را انتخاب و در صورت داشتن کد تخفیف، آن را وارد کنید. پرداخت از درگاه امن بانکی انجام می‌شود.'),
        ('box', 'پیگیری سفارش', 'پس از ثبت سفارش، کد پیگیری نمایش داده می‌شود. وضعیت سفارش را از بخش پروفایل و سفارش‌های من پیگیری کنید.'),
    ]
    tops = [('S', '۸۸ تا ۹۲', '۶۶ تا ۶۸', '۴۴'), ('M', '۹۶ تا ۱۰۰', '۷۰ تا ۷۲', '۴۶'),
            ('L', '۱۰۴ تا ۱۰۸', '۷۴ تا ۷۶', '۴۸'), ('XL', '۱۱۲ تا ۱۱۶', '۷۸ تا ۸۰', '۵۰'),
            ('XXL', '۱۲۰ تا ۱۲۴', '۸۲ تا ۸۴', '۵۲'), ('۳XL', '۱۲۸ تا ۱۳۲', '۸۶ تا ۸۸', '۵۴')]
    tops_rows = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td><td>%s</td></tr>' % (
        e(s), e(ch), e(wa), e(num)) for s, ch, wa, num in tops)
    bottoms = [('۴۴', '۸۲ تا ۸۶', '۱۰۰ تا ۱۰۲'), ('۴۶', '۸۶ تا ۹۰', '۱۰۲ تا ۱۰۴'), ('۴۸', '۹۰ تا ۹۶', '۱۰۴ تا ۱۰۶'),
               ('۵۰', '۹۶ تا ۱۰۲', '۱۰۶ تا ۱۰۸'), ('۵۲', '۱۰۲ تا ۱۰۸', '۱۰۸ تا ۱۱۰'), ('۵۴', '۱۰۸ تا ۱۱۴', '۱۱۰ تا ۱۱۲')]
    bottoms_rows = ''.join('<tr><th scope="row">%s</th><td>%s</td><td>%s</td></tr>' % (e(s), e(wa), e(ln)) for s, wa, ln in bottoms)
    body = page_hero('راهنمای خرید و انتخاب سایز', 'از انتخاب محصول تا تحویل سفارش، در هفت گام ساده با نمد آشنا شوید و سایز درست را انتخاب کنید.',
                     [('خانه', ''), ('راهنمای خرید', None)],
                     meta=[('bag', '۷ گام خرید'), ('ruler', 'جدول سایز'), ('shield', 'خرید امن')])
    body += section('<div class="steps-grid">%s</div>' % ''.join(
        step_card(i + 1, ic, t, d, wide=(i == 6)) for i, (ic, t, d) in enumerate(steps)), cls='section--paper')
    body += section(
        section_head('جدول سایز', 'سایز خود را <span>دقیق انتخاب کنید</span>',
                     'اندازه‌ها بر حسب سانتی‌متر و تقریبی هستند. برای اندازه‌گیری دقیق، متر را دور قسمتی از بدن که به لباس نزدیک‌تر است ببندید.') +
        '<div class="two-col"><div><h3 class="mb-24">بالاتنه و پیراهن مردانه</h3><div class="table-wrap"><table class="data-table">'
        '<thead><tr><th>سایز</th><th>دور سینه (سانتی‌متر)</th><th>دور کمر (سانتی‌متر)</th><th>سایز عددی کت</th></tr></thead>'
        '<tbody>%s</tbody></table></div></div>'
        '<div><h3 class="mb-24">شلوار و کت‌وشلوار</h3><div class="table-wrap"><table class="data-table">'
        '<thead><tr><th>سایز عددی</th><th>دور کمر (سانتی‌متر)</th><th>طول شلوار (سانتی‌متر)</th></tr></thead>'
        '<tbody>%s</tbody></table></div></div></div>'
        '<div class="prose mt-32"><h2>چند نکته برای انتخاب بهتر</h2>'
        '<ul><li>اگر دور سینه شما بین دو سایز قرار گرفت، برای کت‌وشلوار سایز بزرگ‌تر را انتخاب کنید تا اصلاح آن راحت‌تر باشد.</li>'
        '<li>برای پیراهن‌های تابستانی و کتان، اگر فیت آزادتر می‌پسندید یک سایز بالاتر بگیرید.</li>'
        '<li>پیش از سفارش، جدول سایزهای همان محصول را در بخش مشخصات فنی بخوانید.</li></ul></div>' % (
            tops_rows, bottoms_rows), cls='')
    body += cta_band('سایزتان را پیدا نکردید؟',
                     'کافی است قد، وزن و سایز معمول خود را برای ما بنویسید؛ کارشناسان نمد سایز مناسب را پیشنهاد می‌دهند.',
                     [('consultation', '', 'مشاوره رایگان سایز', 'btn btn--gold', True),
                      ('faq', '', 'سوالات متداول', 'btn btn--ghost-light', False)])
    return dict(route=route, page='guid', active='', title='راهنمای خرید و انتخاب سایز | نمد',
                desc='راهنمای گام‌به‌گام خرید از نمد و جدول سایز پیراهن، کت‌وشلوار و شلوار مردانه؛ نکات انتخاب سایز درست.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('راهنمای خرید', route)])])


def return_page():
    route = 'returncondition'
    steps = [
        ('ثبت درخواست', 'از طریق صفحه ارتباط با ما یا تماس تلفنی، درخواست مرجوعی یا تعویض خود را با ذکر کد سفارش ثبت کنید.'),
        ('تأیید کارشناس', 'کارشناس نمد شرایط کالا را بررسی می‌کند و در صورت مشمول بودن، شیوه ارسال مرجوعی را اعلام می‌کند.'),
        ('ارسال کالا', 'کالا را با بسته‌بندی سالم و به همراه فاکتور به نشانی فروشگاه ارسال کنید یا حضوری تحویل دهید.'),
        ('تعویض یا بازگشت وجه', 'پس از دریافت و تأیید کالا، سایز یا رنگ جدید ارسال می‌شود یا مبلغ طی دو روز کاری به حساب شما برمی‌گردد.'),
    ]
    body = page_hero('شرایط مرجوعی و تعویض', 'خرید آنلاین همیشه با ریسک انتخاب سایز همراه است؛ به همین دلیل در نمد ۷ روز برای تعویض یا بازگشت کالا فرصت دارید.',
                     [('خانه', ''), ('شرایط مرجوعی', None)],
                     meta=[('refresh', '۷ روز مهلت تعویض'), ('shield', 'کالای اصل'), ('phone', 'پشتیبانی مرجوعی')])
    body += section(
        '<div class="two-col"><div>%s</div><div>%s</div></div>' % (
            prose(
                '<h2>شرایط پذیرش مرجوعی</h2>'
                '<ul><li>کالا حداکثر تا ۷ روز پس از تحویل به فروشگاه رسیده یا درخواست آن ثبت شده باشد.</li>'
                '<li>لباس شسته نشده، استفاده نشده و برچسب‌های آن سالم باشد.</li>'
                '<li>فاکتور خرید یا کد سفارش ارائه شود.</li>'
                '<li>کالاهای تخفیف‌دار پایان فصل نیز تا ۷ روز قابل تعویض یا بازگشت هستند، مگر در مواردی که هنگام خرید ذکر شده باشد.</li></ul>'
                '<h2>کالاهای غیرقابل مرجوعی</h2>'
                '<p>کالاهای سفارشی که با اندازه یا تغییرات اختصاصی دوخته شده‌اند و همچنین لباس‌های زیر که به دلایل بهداشتی قابل تعویض نیستند، '
                'مشمول مرجوعی نمی‌شوند. کفش نیز در صورتی قابل بازگشت است که کف آن روی سطوح بیرونی استفاده نشده باشد.</p>'
                '<h2>هزینه ارسال مرجوعی</h2>'
                '<p>اگر کالا ایراد فنی داشته باشد یا اشتباه ارسال شده باشد، هزینه ارسال مرجوعی بر عهده نمد است. در صورت انصراف یا انتخاب نادرست سایز، '
                'هزینه ارسال به فروشگاه بر عهده خریدار است. برای تعویض سایز در تهران، امکان جابه‌جایی با پیک هم وجود دارد.</p>'),
            media_frame('p-034.webp', 'بسته‌بندی و ارسال محصولات نمد', 'ratio-4x5',
                        'بسته‌بندی محصولات نمد پیش از ارسال')),
        cls='section--paper')
    body += section(
        section_head('مراحل مرجوعی', 'چهار گام <span>ساده</span>') +
        '<div class="timeline">%s</div>' % ''.join(
            '<div class="timeline__item"><span class="timeline__num">%s</span><div><h3>%s</h3><p>%s</p></div></div>' % (
                fa(i + 1), e(t), e(d)) for i, (t, d) in enumerate(steps)), cls='')
    body += cta_band('می‌خواهید درخواست مرجوعی ثبت کنید؟',
                     'کد سفارش و علت مرجوعی را برای پشتیبانی بفرستید تا سریع‌تر پیگیری شود.',
                     [('contact', '', 'ثبت درخواست مرجوعی', 'btn btn--gold', True),
                      ('faq', '', 'سوالات متداول', 'btn btn--ghost-light', False)])
    return dict(route=route, page='return', active='', title='شرایط مرجوعی و تعویض | نمد',
                desc='شرایط مرجوعی و تعویض کالا در نمد: ۷ روز مهلت، شرایط پذیرش، کالاهای غیرقابل مرجوعی، هزینه ارسال و مراحل ثبت درخواست.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('شرایط مرجوعی', route)])])


def terms_page():
    route = 'terms'
    body = page_hero('قوانین و مقررات', 'با استفاده از سایت نمد، شرایط زیر را می‌پذیرید. لطفاً پیش از ثبت سفارش، این صفحه را بخوانید.',
                     [('خانه', ''), ('قوانین و مقررات', None)],
                     meta=[('info', 'آخرین به‌روزرسانی: پاییز ۱۴۰۵')])
    body += section(
        '<div class="two-col"><div>%s</div><div>%s</div></div>' % (
            prose(
                '<h2>۱. استفاده از سایت</h2>'
                '<p>مطالب، تصاویر، قیمت‌ها و مشخصات محصولات سایت نمد با دقت گردآوری شده است. با این حال ممکن است برخی '
                'اشتباهات تایپی یا تغییرات قیمت پیش بیاید؛ در این صورت نمد حق اصلاح اطلاعات و لغو سفارش با اطلاع به مشتری را دارد.</p>'
                '<h2>۲. ثبت سفارش و پرداخت</h2>'
                '<p>ثبت سفارش به معنی تأیید اطلاعات واردشده توسط مشتری است. پرداخت از طریق درگاه امن بانکی یا روش‌های '
                'اعلام‌شده در صفحه تسویه حساب انجام می‌شود. مسئولیت درستی شماره تماس و نشانی بر عهده خریدار است.</p>'
                '<h2>۳. قیمت‌ها و تخفیف‌ها</h2>'
                '<p>همه قیمت‌ها به تومان و شامل مالیات است. تخفیف‌ها تا پایان مهلت اعلام‌شده یا اتمام موجودی معتبر هستند و '
                'نمی‌توان دو کد تخفیف را همزمان روی یک سفارش اعمال کرد، مگر در کمپین‌های ویژه.</p>'
                '<h2>۴. ارسال سفارش</h2>'
                '<p>زمان تحویل بسته به روش انتخابی (پیک تهران، پست پیشتاز یا تحویل حضوری) متفاوت است. نمد مسئولیتی در قبال '
                'تأخیر ناشی از حوادث غیرمترقبه، تعطیلات رسمی یا آدرس نادرست ندارد، اما برای پیگیری و حل مشکل در کنار شماست.</p>'),
            prose(
                '<h2>۵. بازگشت و تعویض کالا</h2>'
                '<p>شرایط مرجوعی در صفحه <a href="%s">شرایط مرجوعی</a> به‌تفصیل آمده است. به‌طور خلاصه، تا ۷ روز پس از تحویل '
                'با حفظ شرایط کالا امکان تعویض یا بازگشت وجود دارد.</p>'
                '<h2>۶. گارانتی و خدمات پس از فروش</h2>'
                '<p>گارانتی محصولات نمد شامل دوخت و پارچه است و در صفحه <a href="%s">خدمات پس از فروش</a> توضیح داده شده است. '
                'آسیب‌های ناشی از استفاده نادرست یا شست‌وشوی غیراصولی مشمول گارانتی نیست.</p>'
                '<h2>۷. مالکیت معنوی</h2>'
                '<p>نام، لوگو، عکس‌ها و متون سایت نمد متعلق به کاوینیک است و استفاده تجاری از آن‌ها بدون اجازه کتبی مجاز نیست. '
                'استفاده از مطالب مجله نمد با ذکر منبع و پیوند به صفحه اصلی بلامانع است.</p>'
                '<h2>۸. حریم خصوصی</h2>'
                '<p>اطلاعات شخصی شما فقط برای پردازش سفارش و ارتباط مرتبط با خرید استفاده می‌شود و در اختیار شخص ثالث قرار '
                'نمی‌گیرد. در این نسخه نمایشی، هیچ اطلاعاتی روی سرور ذخیره نمی‌شود و داده‌های سبد خرید تنها در مرورگر شما نگه داشته می‌شود.</p>'
                '<h2>۹. پشتیبانی</h2>'
                '<p>برای هرگونه پرسش یا پیگیری با شماره‌های <a href="tel:+98215588747">%s</a> و <a href="tel:+98215552214">%s</a> '
                'یا ایمیل <a href="mailto:%s">%s</a> تماس بگیرید.</p>' % (
                    url('returncondition'), url('AfterSalesService'), PHONES['support1'][0], PHONES['support2'][0], EMAIL, EMAIL))),
        cls='section--paper')
    return dict(route=route, page='terms', active='', title='قوانین و مقررات | نمد',
                desc='قوانین و مقررات استفاده از فروشگاه آنلاین نمد: ثبت سفارش، قیمت‌ها و تخفیف‌ها، ارسال، مرجوعی، گارانتی، مالکیت معنوی و حریم خصوصی.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('قوانین و مقررات', route)])])


def suggestions_page():
    route = 'suggestions'
    body = page_hero('انتقادات و پیشنهادات', 'نظر شما کیفیت خدمات و محصولات نمد را بهتر می‌کند. هر انتقاد، پیشنهاد یا ایده‌ای دارید با ما در میان بگذارید.',
                     [('خانه', ''), ('انتقادات و پیشنهادات', None)],
                     meta=[('heart', 'شنیدن نظر شما'), ('clock', 'بررسی در ساعات کاری'), ('phone', 'پیگیری تلفنی در صورت نیاز')])
    form = (
        '<div class="content-card" data-form-scope><h2>فرم ثبت انتقاد و پیشنهاد</h2>'
        '<p class="muted mb-24">این فرم نمایشی است و پیام شما جایی ارسال نمی‌شود.</p>'
        '<form data-demo-form data-hide-on-success><div class="form-grid">'
        '<div class="field"><label for="sgName">نام و نام خانوادگی <span class="req">*</span></label>'
        '<input class="input" id="sgName" type="text" required autocomplete="name"></div>'
        '<div class="field"><label for="sgPhone">شماره تماس</label>'
        '<input class="input phone-input" id="sgPhone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="اختیاری"></div>'
        '<div class="field field--full"><label for="sgTopic">موضوع</label><select class="select" id="sgTopic">'
        '<option>کیفیت محصول</option><option>فرآیند خرید و سایت</option><option>ارسال و بسته‌بندی</option>'
        '<option>پشتیبانی و خدمات پس از فروش</option><option>پیشنهاد محصول جدید</option><option>سایر موارد</option></select></div>'
        '<div class="field field--full"><label for="sgMsg">متن پیام <span class="req">*</span></label>'
        '<textarea class="textarea" id="sgMsg" rows="6" required placeholder="لطفاً نظر خود را با جزئیات بنویسید تا بهتر بتوانیم بررسی کنیم."></textarea></div>'
        '</div><div class="mt-24"><button class="btn btn--primary btn--lg" type="submit">ثبت پیام</button></div></form>%s</div>'
    ) % form_success('پیام شما ثبت شد. از اینکه در بهتر شدن نمد سهیم هستید سپاسگزاریم.')
    aside = (
        '<div style="display:flex;flex-direction:column;gap:18px">'
        '<div class="content-card"><h2>قول ما به شما</h2><div class="prose mt-16"><ul>'
        '<li>همه پیام‌ها در ساعات کاری خوانده و بررسی می‌شوند.</li>'
        '<li>اگر پیام شما نیاز به پیگیری داشته باشد و شماره تماس گذاشته باشید، با شما تماس می‌گیریم.</li>'
        '<li>پیشنهادهای محصولات جدید در جلسه‌های فصلی تیم تولید بررسی می‌شوند.</li></ul></div></div>'
        '<div class="content-card"><h2>راه‌های دیگر</h2><p class="mt-16">می‌توانید انتقاد یا پیشنهاد خود را از طریق تلفن پشتیبانی '
        'یا حضور در فروشگاه سهروردی هم مطرح کنید.</p><div class="mt-16">%s</div></div></div>'
    ) % link_more('contact', 'ارتباط با ما')
    body += '<div class="cart-page" style="padding-top:0"><div class="container"><div class="two-col">%s%s</div></div></div>' % (form, aside)
    return dict(route=route, page='suggestions', active='', title='انتقادات و پیشنهادات | نمد',
                desc='ثبت انتقاد، پیشنهاد یا ایده برای بهبود محصولات و خدمات نمد؛ شنیدن نظر مشتریان اولویت ماست.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('انتقادات و پیشنهادات', route)])])


def auth_page():
    route = 'loginRegister'
    otp_panel = (
        '<div class="auth-panel" data-auth-panel="otp">'
        '<div class="auth-step" id="otpStep1"><h2 style="font-size:1.4rem">ورود یا ثبت‌نام</h2>'
        '<p>شماره موبایل خود را وارد کنید تا کد تأیید برایتان ارسال شود. اگر حساب نداشته باشید، در همین مرحله ساخته می‌شود.</p>'
        '<form class="auth-step" id="otpForm" novalidate>'
        '<div class="field"><label for="otpPhone">شماره موبایل</label>'
        '<input class="input phone-input" id="otpPhone" type="tel" inputmode="numeric" required autocomplete="tel" placeholder="۰۹۱۲۵۵۵۱۱۲۲">'
        '<span class="field-error" id="otpPhoneError"></span></div>'
        '<button class="btn btn--primary btn--lg btn--block" type="submit">دریافت کد تأیید</button></form>'
        '<p class="otp-hint">نسخه نمایشی: هر شماره ۱۱ رقمی که با ۰۹ شروع شود پذیرفته می‌شود و کد تأیید ۱۲۳۴۵۶ است.</p></div>'
        '<div class="auth-step" id="otpStep2" hidden><h2 style="font-size:1.4rem">کد تأیید را وارد کنید</h2>'
        '<p>کد ۶ رقمی ارسال‌شده به شماره <strong id="otpPhoneShown" dir="ltr"></strong> را وارد کنید.</p>'
        '<form class="auth-step" id="otpVerifyForm" novalidate>'
        '<div class="field"><label for="otpCode">کد تأیید</label>'
        '<input class="input phone-input" id="otpCode" type="text" inputmode="numeric" maxlength="6" required autocomplete="one-time-code" placeholder="۱۲۳۴۵۶">'
        '<span class="field-error" id="otpCodeError"></span></div>'
        '<button class="btn btn--primary btn--lg btn--block" type="submit">تأیید و ورود</button>'
        '<button class="btn btn--ghost btn--block" type="button" id="otpResend">ارسال دوباره کد</button></form>'
        '<p class="otp-hint">کد نمایشی: ۱۲۳۴۵۶</p></div>'
        '<div class="auth-success" id="otpDone" hidden><span class="auth-success__icon">%s</span>'
        '<h2>خوش آمدید</h2><p>ورود نمایشی شما انجام شد. در فروشگاه واقعی، سفارش‌ها، علاقه‌مندی‌ها و امتیازهای شما به این حساب متصل می‌شود.</p>'
        '<div class="mt-16" style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center">'
        '<a class="btn btn--primary" href="%s">رفتن به پروفایل</a><a class="btn btn--outline" href="%s">مشاهده محصولات</a></div></div>'
        '</div>'
    ) % (icon('check'), url('profile'), url('products'))
    pass_panel = (
        '<div class="auth-panel" data-auth-panel="pass" hidden>'
        '<h2 style="font-size:1.4rem">ورود با رمز عبور</h2><p>اگر قبلاً در نمد حساب ساخته‌اید، با شماره موبایل و رمز عبور وارد شوید.</p>'
        '<form class="auth-step" id="passForm" novalidate>'
        '<div class="field"><label for="passPhone">شماره موبایل</label>'
        '<input class="input phone-input" id="passPhone" type="tel" inputmode="numeric" autocomplete="tel" placeholder="۰۹۱۲۵۵۵۱۱۲۲"></div>'
        '<div class="field"><label for="passPassword">رمز عبور</label>'
        '<input class="input" id="passPassword" type="password" autocomplete="current-password" placeholder="حداقل ۴ کاراکتر"></div>'
        '<span class="field-error" id="passError"></span>'
        '<button class="btn btn--primary btn--lg btn--block" type="submit">ورود به حساب</button></form>'
        '<p class="otp-hint">نسخه نمایشی: هر شماره معتبر ۰۹xxxxxxxxx و رمز عبور حداقل ۴ کاراکتری پذیرفته می‌شود.</p>'
        '<div class="auth-success" id="passDone" hidden><span class="auth-success__icon">%s</span>'
        '<h2>خوش آمدید</h2><p>ورود نمایشی با موفقیت انجام شد.</p>'
        '<div class="mt-16" style="display:flex;gap:10px;flex-wrap:wrap;justify-content:center">'
        '<a class="btn btn--primary" href="%s">رفتن به پروفایل</a><a class="btn btn--outline" href="%s">مشاهده محصولات</a></div></div>'
        '</div>'
    ) % (icon('check'), url('profile'), url('products'))
    wrap = (
        '<div class="container"><div class="auth-wrap">'
        '<div class="auth-tabs" role="tablist" aria-label="روش ورود">'
        '<button type="button" role="tab" data-auth-tab="otp" aria-selected="true" aria-controls="otpPanel">ورود با کد یک‌بارمصرف</button>'
        '<button type="button" role="tab" data-auth-tab="pass" aria-selected="false" aria-controls="passPanel">ورود با رمز عبور</button></div>'
        '%s%s</div>'
        '<p class="text-center muted mt-24" style="font-size:.82rem">با ورود یا ثبت‌نام، <a href="%s" style="color:var(--green);font-weight:600">قوانین و مقررات</a> نمد را می‌پذیرید.</p>'
        '</div>'
    ) % (otp_panel, pass_panel, url('terms'))
    body = page_hero('ورود و ثبت‌نام در نمد', 'برای پیگیری سفارش‌ها، ذخیره علاقه‌مندی‌ها و استفاده از امتیازهای وفاداری وارد حساب کاربری خود شوید.',
                     [('خانه', ''), ('ورود و ثبت‌نام', None)]) + '<div class="section section--tight" style="padding-top:0">%s</div>' % wrap
    return dict(route=route, page='auth', active='', title='ورود و ثبت‌نام | نمد',
                desc='ورود و ثبت‌نام در فروشگاه نمد با کد یک‌بارمصرف یا رمز عبور؛ پیگیری سفارش‌ها، علاقه‌مندی‌ها و امتیازهای وفاداری.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('ورود و ثبت‌نام', route)])], noindex=True)
