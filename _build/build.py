# -*- coding: utf-8 -*-
"""Static site builder: renders every page, data.js, sitemap.xml and robots.txt."""
import io
import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

import kit
from kit import *  # noqa

import pages_home as H
import pages_shop as S
import pages_info as I
import pages_blog as B
import pages_misc as M

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def collect_specs():
    """(route, callable) pairs; callables run after ROUTES is populated."""
    specs = []
    specs.append(('', H.home_page))
    specs.append(('products', S.products_page))
    for cp in kit.CAT_PAGES:
        r = 'products/' + cp['slug']
        specs.append((r, (lambda c=cp: S.category_page(c))))
    for p in kit.PRODUCTS:
        r = kit.product_route(p)
        specs.append((r, (lambda q=p: S.product_page(q))))
    specs.append(('basket', S.basket_page))
    specs.append(('basket/invoice', S.invoice_page))
    specs.append(('compare', S.compare_page))
    for r, fn in [
        ('about', I.about_page), ('about/ceo-message', I.ceo_page),
        ('about/company-introduction', I.company_page), ('about/production-line', I.production_page),
        ('AfterSalesService', I.after_sales_page), ('BulkPurchase', I.bulk_page),
        ('consultation', I.consultation_page), ('contact', I.contact_page),
        ('employment', I.employment_page), ('faq', I.faq_page), ('guid', I.guid_page),
        ('returncondition', I.return_page), ('terms', I.terms_page),
        ('suggestions', I.suggestions_page), ('loginRegister', I.auth_page),
    ]:
        specs.append((r, fn))
    specs.append(('blogs', B.blogs_page))
    for post in kit.POSTS:
        r = kit.post_route(post['slug'])
        specs.append((r, (lambda q=post: B.post_page(q))))
    for r, fn in [
        ('brand', M.brand_page), ('brand/lcman', M.lcman_page), ('gallery', M.gallery_page),
        ('news', M.news_page), ('services', M.services_page), ('sets', M.sets_page),
        ('profile', M.profile_dashboard), ('profile/accountorder', M.profile_orders),
        ('profile/addresses', M.profile_addresses), ('profile/editprofile', M.profile_edit),
        ('profile/liked', M.profile_liked), ('profile/wallet', M.profile_wallet),
        ('profile/wallet/pickup', M.profile_pickup), ('profile/score', M.profile_score),
        ('profile/score/history', M.profile_score_history), ('profile/waranties', M.profile_waranties),
        ('profile/installs', M.profile_installs), ('profile/packages', M.profile_packages),
        ('profile/userProduct', M.profile_products), ('profile/BulkPurchase', M.profile_bulk),
    ]:
        specs.append((r, fn))
    return specs


def write(path, text):
    full = os.path.join(ROOT, path.replace('/', os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with io.open(full, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write(text)
    return full


def build_data_js():
    products = []
    for p in kit.PRODUCTS:
        products.append({
            'id': p['id'], 'name': p['name'], 'price': p['price'], 'old': p['old'] or 0,
            'cat': p['cat'], 'img': p['img'], 'img_path': p['img_path'], 'slug': p['slug'],
            'short': p['short'], 'specs': [list(x) for x in p['specs']],
            'sizes': list(p['sizes']), 'sold': list(p['sold']), 'colors': [list(c) for c in p['colors']],
            'sales': p.get('sales', 0), 'added': p.get('added', ''), 'stock': p.get('stock', 0),
            'inStock': bool(p['inStock']), 'look': list(p['look']),
        })
    cats = [{'key': c['key'], 'name': c['name'], 'slug': c['route'].strip('/').split('/')[-1]} for c in kit.CATS]
    cfg = {
        'freeShipping': 5000000,
        'shipping': {'post': 450000, 'courier': 750000, 'pickup': 0},
        'coupons': {'NAMAD10': {'type': 'percent', 'value': 10, 'max': 3000000},
                    'TEHRAN': {'type': 'shipping'}},
    }
    payload = {'products': products, 'categories': cats, 'categoryFilters': {}, 'config': cfg}
    txt = '/* نمد | داده محصولات برای فروشگاه ساده جاوااسکریپت (بدون نیاز به سرور) */\n' \
          'window.NAMAD = ' + json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + ';\n'
    write('assets/js/data.js', txt)
    return len(products)


def build_sitemap(results):
    skip_pages = {'profile', '404'}
    skip_routes = {'basket', 'invoice', 'compare', 'loginRegister'}
    urls = []
    for res in results:
        r = res['route']
        if res.get('noindex') or res.get('page') in skip_pages or r in skip_routes:
            continue
        loc = kit.abs_url(r)
        if r == '':
            pr = '1.0'
        elif r.startswith('product/') or r.startswith('products/'):
            pr = '0.8'
        elif r.startswith('blogs/'):
            pr = '0.6'
        else:
            pr = '0.7'
        urls.append((loc, pr))
    lastmod = '2026-12-21'
    out = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, pr in urls:
        out.append('  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>%s</priority></url>' % (
            loc.replace('&', '&amp;'), lastmod, pr))
    out.append('</urlset>')
    write('sitemap.xml', '\n'.join(out) + '\n')
    return len(urls)


def main():
    specs = collect_specs()
    kit.ROUTES = set(r for r, _ in specs)
    assert len(kit.ROUTES) == len(specs), 'duplicate routes in specs'
    results = []
    for r, fn in specs:
        kit.CUR = kit.out_file(r)
        res = fn()
        assert res['route'] == r, (r, res['route'])
        html = kit.page_shell(**res)
        write(kit.out_file(r), html)
        results.append(res)
    # 404 page (rendered at root context, written to /404.html)
    kit.CUR = '404.html'
    nf = M.not_found_page()
    nf_res = dict(nf)
    html404 = kit.page_shell(route='', **nf_res)
    write('404.html', html404)
    nprod = build_data_js()
    nsm = build_sitemap(results)
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: https://namad.shop/sitemap.xml\n')
    print('pages:', len(results), '+ 404')
    print('data.js products:', nprod)
    print('sitemap urls:', nsm)


if __name__ == '__main__':
    main()
