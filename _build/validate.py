# -*- coding: utf-8 -*-
"""Static checks over the built site."""
import io
import json
import os
import re
import sys
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
SITE = 'https://namad.shop/'
ALLOWED_HOSTS = {'instagram.com', 'telegram.org', 'wa.me', 'x.com', 'youtube.com', 'ble.ir', 'eitaa.com',
                 'www.openstreetmap.org', 'namad.shop', 'www.namad.shop', 'schema.org', 'www.w3.org'}

errors = []
warnings = []


def err(page, msg):
    errors.append('%s: %s' % (page, msg))


def warn(page, msg):
    warnings.append('%s: %s' % (page, msg))


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.skip = 0
        self.text = []
        self.text_ltr = []
        self.ltr_depth = 0
        self.links = []
        self.imgs = []
        self.scripts = []
        self.styles = []
        self.title = ''
        self.in_title = False
        self.metas = []
        self.links_tag = []
        self.html_attrs = {}
        self.body_attrs = {}
        self.ids = []
        self.classes = set()
        self.attrs_all = []
        self.labels = []
        self.in_label = 0
        self.jsonld = []
        self.in_jsonld = False
        self.cur_jsonld = ''
        self.headings = []
        self.cur_h = None
        self.in_main = False
        self.buttons = 0
        self.inputs = []
        self.forms = []
        self.details = 0
        self.tables = 0
        self.lazy_imgs = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.attrs_all.append((tag, a))
        if tag in ('script', 'style'):
            self.skip += 1
        if tag == 'html':
            self.html_attrs = a
        if tag == 'body':
            self.body_attrs = a
        if tag == 'main':
            self.in_main = True
        if tag == 'title':
            self.in_title = True
        if tag == 'label':
            self.in_label += 1
        if tag == 'details':
            self.details += 1
        if tag == 'table':
            self.tables += 1
        if tag == 'button':
            self.buttons += 1
        if tag == 'form':
            self.forms.append(a)
        if tag == 'input':
            self.inputs.append(a)
        if tag == 'img':
            self.imgs.append(a)
        if 'dir' in a and a['dir'] == 'ltr':
            self.ltr_depth += 1
        if tag == 'meta':
            self.metas.append(a)
        if tag == 'link':
            self.links_tag.append(a)
        if 'id' in a:
            self.ids.append(a['id'])
        if 'class' in a:
            self.classes.update(a['class'].split())
        if tag in ('a', 'area') and 'href' in a:
            self.links.append(a)
        if tag in ('link', 'script', 'img', 'source') and ('src' in a or 'href' in a):
            u = a.get('src') or a.get('href')
            if u and tag != 'link':
                self.links.append({'href': u, 'rel': a.get('rel', '')})
        if tag == 'script' and a.get('type') == 'application/ld+json':
            self.in_jsonld = True
            self.cur_jsonld = ''
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6'):
            self.cur_h = [tag, '']

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        if tag == 'script' and self.in_jsonld:
            self.jsonld.append(self.cur_jsonld)
            self.in_jsonld = False
        if tag == 'title':
            self.in_title = False
        if tag == 'main':
            self.in_main = False
        if tag == 'label':
            self.in_label = max(0, self.in_label - 1)
        if tag in ('h1', 'h2', 'h3', 'h4', 'h5', 'h6') and self.cur_h:
            self.headings.append(tuple(self.cur_h))
            self.cur_h = None
        if tag in ('a',):
            pass

    def handle_data(self, data):
        if self.in_title:
            self.title += data
            return
        if self.cur_h is not None:
            self.cur_h[1] += data
        if self.in_jsonld:
            self.cur_jsonld += data
            return
        if self.skip:
            if self.in_title:
                self.title += data
            return
        if self.in_title:
            return
        self.text.append(data)
        if self.ltr_depth and self.in_main:
            self.text_ltr.append(data)
        if self.in_label:
            pass

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag in ('img', 'input', 'meta', 'link', 'br', 'hr'):
            pass
        if tag in ('script', 'style'):
            self.skip = max(0, self.skip - 1)
        if tag == 'img':
            pass


def strip_ltr_attr_parsing():
    pass


def walk_pages():
    pages = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        rel = os.path.relpath(dirpath, ROOT).replace(os.sep, '/')
        if rel.startswith(('_build', '_tmp', 'assets', '.git')):
            continue
        if 'index.html' in filenames:
            pages.append(rel + '/index.html' if rel != '.' else 'index.html')
    pages.append('404.html')
    return sorted(set(pages))


DIGIT_OK = re.compile(r'^[A-Za-z][A-Za-z0-9\-]*$')


def check_visible(page, text_nodes):
    for t in text_nodes:
        s = t.strip()
        if not s:
            continue
        if 'گلاریس' in s or 'لورام' in s.lower() or 'lorem' in s.lower():
            err(page, 'forbidden legacy/placeholder word: %r' % s[:60])
        if '—' in s or '–' in s:
            err(page, 'long dash in text: %r' % s[:70])
        if '%s' in s or '%d' in s or '{%' in s or '%(' in s:
            err(page, 'format artifact in text: %r' % s[:70])
        if re.search(r'[A-Za-z\u0600-\u06FF]\?[A-Za-z\u0600-\u06FFés]', s):
            if '?' in s and re.search(r'[A-Za-z]\?', s):
                err(page, 'mojibake ? in text: %r' % s[:70])
        for m in re.finditer(r'[0-9]+', s):
            # allow latin code tokens like NM-1403-0451 / OTP placeholders
            seg = re.sub(r'[^A-Za-z0-9\-_ ]', ' ', s)
            tokens = [w for w in seg.split() if any(ch.isdigit() for ch in w)]
            if any(DIGIT_OK.match(w) for w in tokens):
                continue
            err(page, 'ASCII digits in visible text: %r' % s[:70])
            break


def main():
    pages = walk_pages()
    titles = {}
    descs = {}
    canon = {}
    total_imgs = 0
    missing_assets = set()
    hooks_report = []
    for page in pages:
        fp = os.path.join(ROOT, page.replace('/', os.sep))
        if not os.path.exists(fp):
            err(page, 'missing file')
            continue
        html = io.open(fp, encoding='utf-8').read()
        p = P()
        try:
            p.feed(html)
        except Exception as ex:
            err(page, 'HTML parse error: %s' % ex)
            continue
        if p.html_attrs.get('lang') != 'fa-IR' or p.html_attrs.get('dir') != 'rtl':
            err(page, 'html lang/dir wrong: %r' % p.html_attrs)
        # head
        if not p.title.strip():
            err(page, 'empty title')
        titles.setdefault(p.title.strip(), []).append(page)
        md = [m for m in p.metas if m.get('name') == 'description']
        if not md or len(md[0].get('content', '').strip()) < 50:
            err(page, 'missing/short meta description')
        else:
            descs.setdefault(md[0]['content'].strip(), []).append(page)
        cn = [l for l in p.links_tag if l.get('rel') == 'canonical']
        if not cn:
            err(page, 'missing canonical')
        else:
            canon.setdefault(cn[0].get('href'), []).append(page)
        ogu = [m for m in p.metas if m.get('property') == 'og:image']
        if not ogu:
            err(page, 'missing og:image')
        # jsonld
        for j in p.jsonld:
            try:
                obj = json.loads(j)
            except Exception as ex:
                err(page, 'invalid JSON-LD: %s' % ex)
        # h1
        h1s = [h for h in p.headings if h[0] == 'h1']
        if len(h1s) != 1:
            err(page, 'h1 count = %d' % len(h1s))
        # skip link & main
        if 'id="main"' not in html:
            err(page, 'no main#main')
        if 'data-root=' not in html[:400]:
            err(page, 'no data-root on html')
        # ids duplicate
        dups = set(i for i in p.ids if p.ids.count(i) > 1)
        if dups:
            warn(page, 'duplicate ids: %s' % ', '.join(sorted(dups)[:6]))
        # imgs
        for im in p.imgs:
            total_imgs += 1
            src = im.get('src', '')
            if not src:
                err(page, 'img without src')
                continue
            if src.startswith('data:'):
                continue
            if 'alt' not in im:
                err(page, 'img without alt: %s' % src)
            if not im.get('width') or not im.get('height'):
                err(page, 'img missing width/height: %s' % src)
            if im.get('loading') not in ('lazy', 'eager'):
                err(page, 'img missing loading attr: %s' % src)
            if im.get('loading') == 'lazy':
                p.lazy_imgs += 1
            if not re.match(r'^(https?:)?//', src):
                target = os.path.normpath(os.path.join(os.path.dirname(fp), unquote(src.split('?')[0].split('#')[0])))
                if not os.path.exists(target):
                    err(page, 'missing image file: %s' % src)
        # links/assets
        for l in p.links:
            href = (l.get('href') or '').strip()
            if not href or href.startswith('data:'):
                continue
            if href.startswith('#') or href.startswith('mailto:') or href.startswith('tel:'):
                if href.startswith('tel:') and not re.match(r'^tel:\+?[0-9]+$', href):
                    err(page, 'bad tel link: %s' % href)
                continue
            if href.startswith(('http://', 'https://', '//')):
                host = urlsplit('https:' + href if href.startswith('//') else href).hostname or ''
                if not any(host == h or host.endswith('.' + h) for h in ALLOWED_HOSTS):
                    err(page, 'external hotlink/asset not allowed: %s' % href)
                if l.get('target') == '_blank' and 'noopener' not in (l.get('rel') or ''):
                    err(page, 'target=_blank without rel=noopener: %s' % href)
                continue
            path = unquote(href.split('#')[0].split('?')[0])
            if not path:
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(fp), path))
            if not target.startswith(ROOT):
                err(page, 'link escapes root: %s' % href)
                continue
            if not os.path.exists(target):
                err(page, 'broken link/asset: %s' % href)
                if path not in missing_assets:
                    missing_assets.add(path)
            elif path.endswith('.html') or os.path.isdir(target):
                pass
            elif os.path.splitext(path)[1] in ('.css', '.js', '.webp', '.jpg', '.png', '.woff2', '.ico', '.svg', '.json'):
                pass
            else:
                err(page, 'unexpected link type: %s' % href)
        # link rel stylesheet/preload hrefs
        for lt in p.links_tag:
            href = lt.get('href', '')
            if href.startswith('http'):
                if lt.get('rel') == 'canonical':
                    continue
                err(page, 'external <link>: %s' % href)
            elif href and not href.startswith('data:'):
                target = os.path.normpath(os.path.join(os.path.dirname(fp), unquote(href)))
                if not os.path.exists(target):
                    err(page, 'missing link target: %s' % href)
        # text checks
        check_visible(page, p.text)
        # inline styles / scripts shouldn't have long dashes or legacy word
        if 'گلاریس' in html:
            err(page, 'legacy word in html source')
        # required global hooks
        for need in ('id="cartDrawer"', 'id="wishlistDrawer"', 'id="searchOverlay"', 'id="quickView"', 'id="lightbox"',
                     'data-open-search', 'data-open-cart', 'data-open-wishlist', 'id="mobileNav"', 'id="megaPanel"', 'id="siteHeader"'):
            if need not in html:
                err(page, 'missing global hook %s' % need)
        hooks_report.append((page, len(html), total_imgs))
    # uniqueness
    for t, pgs in titles.items():
        if len(pgs) > 1:
            err('titles', 'duplicate title %r on %s' % (t, pgs))
    for d, pgs in descs.items():
        if len(pgs) > 1:
            err('meta', 'duplicate description on %s' % pgs)
    print('pages checked:', len(pages))
    print('images checked:', total_imgs)
    print('errors:', len(errors))
    for x in errors[:120]:
        print('  E', x)
    print('warnings:', len(warnings))
    for x in warnings[:40]:
        print('  W', x)


if __name__ == '__main__':
    main()
