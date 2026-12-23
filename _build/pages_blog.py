# -*- coding: utf-8 -*-
"""Magazine index and article pages."""
import re as _re
from kit import *  # noqa
import data_posts as _dp
from pages_shop import crumbs_ld

ARTICLES = _dp.ARTICLES


def _plain(html):
    txt = _re.sub(r'<[^>]+>', ' ', html)
    txt = _re.sub(r'\s+', ' ', txt).strip()
    return txt


def _cover_abs(post):
    return abs_url('assets/images/pinterest/' + post['cover'])


def blogs_page():
    route = 'blogs'
    featured = POSTS[0]
    rest = POSTS[1:]
    cats = []
    for p in POSTS:
        if p['cat'] not in cats:
            cats.append(p['cat'])
    fw, fh = pin_dims(featured['cover'])
    fimg = img_tag('assets/images/pinterest/' + featured['cover'], featured['title'], fw, fh, eager=True)
    filters = '<button type="button" data-blog-filter="all" aria-pressed="true">همه مقالات</button>' + ''.join(
        '<button type="button" data-blog-filter="%s" aria-pressed="false">%s</button>' % (e(c), e(c)) for c in cats)
    featured_html = (
        '<article class="blog-featured" data-blog-cat="%s">'
        '<a class="blog-featured__cover" href="%s" tabindex="-1" aria-hidden="true">%s</a>'
        '<div class="blog-featured__body">'
        '<div class="post-meta"><span>%s</span><span class="dot"></span><span>%s</span><span class="dot"></span><span>%s</span></div>'
        '<h2><a href="%s">%s</a></h2><p>%s</p>'
        '<div>%s</div></div></article>'
    ) % (e(featured['cat']), url(post_route(featured['slug'])), fimg, e(featured['cat']), e(featured['date']), e(featured['read']),
         url(post_route(featured['slug'])), e(featured['title']), e(featured['excerpt']),
         link_more(post_route(featured['slug']), 'خواندن مقاله کامل'))
    grid = '<div class="blog-grid">%s</div>' % ''.join(post_card(p, with_cat_attr=True) for p in rest)
    body = page_hero('مجله نمد', 'راهنمای استایل، ترندها و نکات نگهداری پوشاک مردانه؛ مقاله‌هایی کوتاه و کاربردی از تیم نمد.',
                     [('خانه', ''), ('مجله نمد', None)],
                     meta=[('clock', 'مطالعه ۴ تا ۶ دقیقه‌ای'), ('grid', '%s مقاله' % fa(len(POSTS)))])
    body += '<section class="section section--tight"><div class="container">%s<div class="blog-filter" role="group" aria-label="فیلتر موضوع مقالات">%s</div>%s</div></section>' % (
        featured_html, filters, grid)
    body += cta_band('استایل تازه را از کالکشن نمد انتخاب کنید',
                     'مقاله‌ها را بخوانید، بعد محصولات هماهنگ را در فروشگاه ببینید.',
                     [('products', '', 'مشاهده محصولات', 'btn btn--gold', True),
                      ('consultation', '', 'مشاوره استایل', 'btn btn--ghost-light', False)])
    return dict(route=route, page='blogs', active='blogs', title='مجله نمد | راهنمای استایل و پوشاک مردانه',
                desc='مجله نمد: مقالات کاربردی درباره استایل مردانه، ترندهای پوشاک، کت‌وشلوار، شلوار جین و نکات نگهداری لباس.',
                body=body, jsonld=[crumbs_ld([('خانه', ''), ('مجله نمد', route)])])


def post_page(post):
    slug = post['slug']
    route = post_route(slug)
    article = ARTICLES[slug]
    others = [p for p in POSTS if p['slug'] != slug]
    same = [p for p in others if p['cat'] == post['cat']]
    related_aside = (same + [p for p in others if p not in same])[:5]
    related_cards = (same + [p for p in others if p not in same])[:3]
    cw, ch = pin_dims(post['cover'])
    cover = img_tag('assets/images/pinterest/' + post['cover'], post['title'], cw, ch, eager=True)
    plain = _plain(article)
    desc = post['excerpt']
    if len(desc) > 165:
        desc = desc[:160].rstrip() + '…'
    aside = (
        '<aside class="article-aside" aria-label="مطالب مرتبط">'
        '<div class="aside-card"><h3>مقالات دیگر مجله</h3><div class="aside-links">%s</div></div>'
        '<div class="aside-card article-cta"><h3>استایل تازه‌تان را از نمد بگیرید</h3>'
        '<p>کالکشن کت‌وشلوار، پیراهن، ست و شلوار مردانه با دوخت تهران را ببینید.</p>'
        '<a class="btn btn--gold btn--sm" href="%s">مشاهده محصولات%s</a></div>'
        '</aside>'
    ) % (''.join('<a href="%s">%s</a>' % (url(post_route(p['slug'])), e(p['title'])) for p in related_aside),
         url('products'), arrow_left())
    body = (
        '<div class="article-hero"><div class="container">'
        '<nav class="breadcrumbs" aria-label="مسیر صفحه" style="justify-content:center">'
        '<a href="%s">خانه</a><span class="sep">/</span><a href="%s">مجله نمد</a><span class="sep">/</span>'
        '<span aria-current="page">%s</span></nav>'
        '<header class="article-head"><div class="post-meta"><span>%s</span><span class="dot"></span>'
        '<span>%s</span><span class="dot"></span><span>%s</span></div>'
        '<h1>%s</h1><p>%s</p></header>'
        '<div class="article-cover">%s</div></div></div>'
    ) % (url(''), url('blogs'), e(post['title']), e(post['cat']), e(post['date']), e(post['read']),
         e(post['title']), e(post['excerpt']), cover)
    body += '<section class="section section--tight" style="padding-top:34px"><div class="container"><div class="article-layout">%s%s</div></div></section>' % (
        '<article class="article-body">%s</article>' % article, aside)
    body += '<section class="section section--surface"><div class="container">%s<div class="blog-grid">%s</div></div></section>' % (
        section_head('ادامه بخوانید', 'مقالات <span>پیشنهادی</span>', link=('blogs', 'همه مقالات مجله')),
        ''.join(post_card(p) for p in related_cards))
    article_ld = {
        '@context': 'https://schema.org', '@type': 'Article',
        'headline': post['title'], 'description': desc, 'inLanguage': 'fa-IR',
        'articleSection': post['cat'], 'wordCount': len(plain.split()),
        'datePublished': post['iso'], 'dateModified': post['iso'],
        'image': [_cover_abs(post)],
        'author': {'@type': 'Organization', 'name': 'نمد', 'url': SITE},
        'publisher': {'@type': 'Organization', 'name': 'نمد',
                      'logo': {'@type': 'ImageObject', 'url': abs_url('assets/images/brand/logo.png')}},
        'mainEntityOfPage': {'@type': 'WebPage', '@id': abs_url(route)},
    }
    return dict(route=route, page='post', active='blogs', title='%s | مجله نمد' % post['title'], desc=desc,
                body=body, og_image='assets/images/pinterest/' + post['cover'],
                preload_image='assets/images/pinterest/' + post['cover'],
                jsonld=[article_ld, crumbs_ld([('خانه', ''), ('مجله نمد', 'blogs'), (post['title'], route)])])
