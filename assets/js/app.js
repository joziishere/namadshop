/* ==========================================================================
   نمد | Cavinik — shared storefront behaviour (vanilla JS, localStorage)
   ========================================================================== */
(function () {
  'use strict';

  const DATA = window.NAMAD || { products: [], categories: [], categoryFilters: {}, config: {} };
  const PRODUCTS = DATA.products || [];
  const CATS = DATA.categories || [];
  const CFG = DATA.config || {};
  const ROOT = document.documentElement.getAttribute('data-root') || '';
  const PAGE = document.body.getAttribute('data-page') || '';
  const REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FA_DIGITS = '۰۱۲۳۴۵۶۷۸۹';
  const EN_DIGITS = '0123456789';

  /* ---------------- basic helpers ---------------- */
  function qs(sel, ctx) { return (ctx || document).querySelector(sel); }
  function qsa(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function toFa(s) { return String(s == null ? '' : s).replace(/\d/g, function (d) { return FA_DIGITS[+d]; }); }
  function toEn(s) {
    return String(s == null ? '' : s)
      .replace(/[۰-۹]/g, function (d) { return EN_DIGITS[FA_DIGITS.indexOf(d)]; })
      .replace(/[٠-٩]/g, function (d) { return EN_DIGITS['٠١٢٣٤٥٦٧٨٩'.indexOf(d)]; });
  }
  function faNum(n) {
    const num = Math.round(Number(n) || 0);
    return toFa(String(Math.abs(num)).replace(/\B(?=(\d{3})+(?!\d))/g, '٬')).replace(/^/, num < 0 ? '-' : '');
  }
  function toman(n) { return faNum(n) + ' تومان'; }
  function esc(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }
  function norm(s) {
    return toEn(String(s == null ? '' : s))
      .replace(/[يى]/g, 'ی').replace(/ك/g, 'ک').replace(/[ۀة]/g, 'ه').replace(/[أإآ]/g, 'ا')
      .replace(/[\u064B-\u065F\u0670\u200c]/g, ' ').replace(/[-_]/g, ' ')
      .toLowerCase().replace(/\s+/g, ' ').trim();
  }
  function pad2(n) { return String(n).padStart(2, '0'); }
  function debounce(fn, ms) { let t; return function () { const a = arguments, c = this; clearTimeout(t); t = setTimeout(function () { fn.apply(c, a); }, ms); }; }

  function pUrl(p) { return ROOT + 'product/' + encodeURIComponent(p.slug) + '/index.html'; }
  function catUrl(slug) { return ROOT + 'products/' + encodeURIComponent(slug) + '/index.html'; }
  function imgUrl(path) { return ROOT + path; }
  function findP(id) { return PRODUCTS.find(function (p) { return String(p.id) === String(id); }); }
  function catName(p) { const c = CATS.find(function (x) { return x.key === p.cat; }); return c ? c.name : ''; }
  function pCode(p) { return faNum(p.id); }
  function discountPct(p) { return p.old > p.price && p.old > 0 ? Math.round((p.old - p.price) / p.old * 100) : 0; }
  function isInStock(p) { return !!p.inStock && p.price > 0; }
  function firstAvailableSize(p) { return (p.sizes || []).find(function (s) { return (p.sold || []).indexOf(s) === -1; }) || ''; }
  function firstColor(p) { return (p.colors && p.colors[0]) ? p.colors[0][0] : ''; }

  let BEST_IDS = [], NEW_IDS = [];
  (function () {
    BEST_IDS = PRODUCTS.slice().sort(function (a, b) { return (b.sales || 0) - (a.sales || 0); }).slice(0, 5).map(function (p) { return String(p.id); });
    NEW_IDS = PRODUCTS.slice().sort(function (a, b) { return String(b.added || '').localeCompare(String(a.added || '')); }).slice(0, 6).map(function (p) { return String(p.id); });
  })();
  function isBest(p) { return BEST_IDS.indexOf(String(p.id)) !== -1; }
  function isNew(p) { return NEW_IDS.indexOf(String(p.id)) !== -1; }

  /* ---------------- inline icons ---------------- */
  function svg(path, extra) {
    return '<svg class="icon' + (extra ? ' ' + extra : '') + '" aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">' + path + '</svg>';
  }
  const ICON = {
    heart: svg('<path d="M20.8 4.6a5.5 5.5 0 0 0-7.8 0L12 5.7l-1-1.1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8Z"/>'),
    bag: svg('<path d="M6 8h12l1 12H5L6 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>'),
    eye: svg('<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12Z"/><circle cx="12" cy="12" r="3"/>'),
    plus: svg('<path d="M12 5v14M5 12h14"/>'),
    minus: svg('<path d="M5 12h14"/>'),
    trash: svg('<path d="M4 7h16M9 7V5h6v2M6 7l1 13h10l1-13M10 11v5M14 11v5"/>'),
    check: svg('<path d="m5 12 4.5 4.5L19 7"/>'),
    arrowLeft: svg('<path d="M19 12H5M11 6l-6 6 6 6"/>', 'icon--arrow'),
    arrowRight: svg('<path d="M5 12h14M13 6l6 6-6 6"/>', 'icon--arrow'),
    compare: svg('<path d="M8 4 4 8l4 4M4 8h14M16 20l4-4-4-4M20 16H6"/>'),
    close: svg('<path d="M6 6l12 12M18 6 6 18"/>'),
    info: svg('<circle cx="12" cy="12" r="9"/><path d="M12 11v6M12 7.5v.5"/>'),
    truck: svg('<path d="M3 6h11v10H3zM14 9h4l3 3v4h-7z"/><circle cx="7" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/>'),
    shield: svg('<path d="M12 3 5 6v6c0 4.4 3 7.6 7 9 4-1.4 7-4.6 7-9V6l-7-3Z"/><path d="m9 12 2 2 4-4"/>'),
    zoom: svg('<circle cx="11" cy="11" r="6.5"/><path d="m20 20-4.2-4.2M11 8.5v5M8.5 11h5"/>'),
    star: svg('<path d="m12 3 2.7 5.7 6.2.8-4.6 4.3 1.2 6.1L12 17l-5.5 3 1.2-6.2L3.1 9.5l6.2-.8L12 3Z"/>'),
    search: svg('<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>')
  };

  /* ---------------- storage ---------------- */
  const store = {
    get: function (key, fb) { try { const raw = localStorage.getItem(key); return raw ? JSON.parse(raw) : fb; } catch (e) { return fb; } },
    set: function (key, val) { try { localStorage.setItem(key, JSON.stringify(val)); } catch (e) {} }
  };
  const K = { cart: 'namad_cart', wish: 'namad_wishlist', compare: 'namad_compare', coupon: 'namad_coupon' };
  let cart = store.get(K.cart, []);
  if (!Array.isArray(cart)) cart = [];
  cart = cart.filter(function (it) { return it && findP(it.id) && it.qty > 0; }).map(function (it) {
    return { id: String(it.id), size: it.size || '', color: it.color || '', qty: Math.min(20, Math.max(1, parseInt(it.qty, 10) || 1)) };
  });
  let wishlist = store.get(K.wish, []);
  if (!Array.isArray(wishlist)) wishlist = [];
  wishlist = wishlist.map(String).filter(function (id) { return findP(id); });
  let compareList = store.get(K.compare, []);
  if (!Array.isArray(compareList)) compareList = [];
  compareList = compareList.map(String).filter(function (id) { return findP(id); }).slice(0, 4);
  let coupon = store.get(K.coupon, null);
  if (typeof coupon !== 'string') coupon = null;

  const FREE_THRESHOLD = CFG.freeShipping || 5000000;
  const SHIP = { post: 450000, courier: 750000, pickup: 0 };
  const COUPONS = {
    NAMAD10: { type: 'percent', value: 10, cap: 3000000, label: 'تخفیف ۱۰ درصدی تا سقف ۳٬۰۰۰٬۰۰۰ تومان' },
    TEHRAN: { type: 'shipping', label: 'ارسال رایگان برای این سفارش' }
  };

  function saveCart() { store.set(K.cart, cart); }
  function saveWish() { store.set(K.wish, wishlist); }
  function saveCompare() { store.set(K.compare, compareList); }
  function saveCoupon() { store.set(K.coupon, coupon); }
  function cartKey(it) { return it.id + '|' + it.size + '|' + it.color; }
  function cartCount() { return cart.reduce(function (n, it) { return n + it.qty; }, 0); }
  function cartSubtotal() { return cart.reduce(function (sum, it) { const p = findP(it.id); return sum + (p ? p.price * it.qty : 0); }, 0); }
  function has(id) { return !!findP(id); }

  /* ---------------- toast ---------------- */
  function toast(msg) {
    const wrap = qs('#toastWrap');
    if (!wrap) return;
    const el = document.createElement('div');
    el.className = 'toast';
    el.setAttribute('role', 'status');
    el.innerHTML = ICON.check + '<span>' + esc(msg) + '</span>';
    wrap.appendChild(el);
    setTimeout(function () { el.style.transition = 'opacity .3s, transform .3s'; el.style.opacity = '0'; el.style.transform = 'translateY(8px)'; }, 2600);
    setTimeout(function () { el.remove(); }, 3000);
  }

  /* ---------------- layers (drawers, modals, search, lightbox) ---------------- */
  const layers = [];
  const overlay = qs('#pageOverlay');
  const FOCUSABLE = 'a[href], button:not([disabled]), input:not([disabled]):not([type="hidden"]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])';
  function isVisible(el) { return !!(el && (el.getClientRects().length || el === document.activeElement)); }
  function focusables(el) { return qsa(FOCUSABLE, el).filter(isVisible); }
  function syncOverlay() {
    if (!overlay) return;
    const need = layers.some(function (l) { return l.opts.overlay !== false; });
    if (need) {
      overlay.hidden = false;
      requestAnimationFrame(function () { overlay.classList.add('is-open'); });
    } else {
      overlay.classList.remove('is-open');
      setTimeout(function () {
        if (!layers.some(function (l) { return l.opts.overlay !== false; })) overlay.hidden = true;
      }, 320);
    }
  }
  function openLayer(el, opts) {
    if (!el) return;
    if (layers.some(function (l) { return l.el === el; })) return;
    opts = opts || {};
    const prev = document.activeElement;
    el.hidden = false;
    el.setAttribute('aria-hidden', 'false');
    requestAnimationFrame(function () { el.classList.add('is-open'); });
    layers.push({ el: el, opts: opts, prev: prev });
    syncOverlay();
    document.body.classList.add('no-scroll');
    setTimeout(function () {
      const f = el.querySelector('[data-autofocus]') || focusables(el)[0];
      if (f) f.focus({ preventScroll: true });
    }, 80);
  }
  function closeLayer(el) {
    const idx = layers.findIndex(function (l) { return l.el === el; });
    if (idx === -1) return;
    const layer = layers[idx];
    const wasTop = idx === layers.length - 1;
    layers.splice(idx, 1);
    el.classList.remove('is-open');
    el.setAttribute('aria-hidden', 'true');
    setTimeout(function () { if (!layers.some(function (l) { return l.el === el; })) el.hidden = true; }, 420);
    syncOverlay();
    if (layer.opts.onClose) { try { layer.opts.onClose(); } catch (e) {} }
    if (wasTop) {
      if (layers.length) {
        const top = layers[layers.length - 1];
        setTimeout(function () {
          const f = top.el.querySelector('[data-autofocus]') || focusables(top.el)[0];
          if (f) f.focus({ preventScroll: true });
        }, 60);
      } else {
        document.body.classList.remove('no-scroll');
        if (layer.prev && typeof layer.prev.focus === 'function' && isVisible(layer.prev)) layer.prev.focus({ preventScroll: true });
      }
    }
  }
  if (overlay) overlay.addEventListener('click', function () {
    if (filterOpen) { setFilterOpen(false); return; }
    const top = layers[layers.length - 1];
    if (top && top.opts.overlay !== false) closeLayer(top.el);
  });
  document.addEventListener('keydown', function (e) {
    if (filterOpen && !layers.length) {
      if (e.key === 'Escape') { setFilterOpen(false); return; }
    }
    const top = layers[layers.length - 1];
    if (!top) return;
    if (e.key === 'Escape') {
      if (top.opts.noEsc) return;
      e.preventDefault();
      closeLayer(top.el);
      return;
    }
    if (top.opts.lightbox && (e.key === 'ArrowLeft' || e.key === 'ArrowRight')) {
      e.preventDefault();
      lightboxStep(e.key === 'ArrowLeft' ? 1 : -1);
      return;
    }
    if (e.key === 'Tab') {
      const f = focusables(top.el);
      if (!f.length) { e.preventDefault(); return; }
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && (document.activeElement === first || !top.el.contains(document.activeElement))) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && (document.activeElement === last || !top.el.contains(document.activeElement))) { e.preventDefault(); first.focus(); }
    }
  });

  /* ---------------- cards ---------------- */
  function badgesHTML(p) {
    const out = !isInStock(p);
    let html = '';
    if (out) html += '<span class="badge badge--out">ناموجود</span>';
    else if (p.old > p.price) html += '<span class="badge badge--sale">' + toFa(discountPct(p)) + '٪ تخفیف</span>';
    if (!out && isBest(p)) html += '<span class="badge badge--best">پرفروش</span>';
    if (!out && !isBest(p) && isNew(p)) html += '<span class="badge badge--new">جدید</span>';
    return html;
  }
  function priceHTML(p) {
    if (!isInStock(p)) return '<span class="price-out">ناموجود</span>';
    return '<span class="price">' + faNum(p.price) + '<small>تومان</small></span>' +
      (p.old > p.price ? '<span class="price-old">' + faNum(p.old) + '</span>' : '');
  }
  function cardHTML(p) {
    const out = !isInStock(p);
    const active = wishlist.indexOf(String(p.id)) !== -1;
    const colors = (p.colors || []).slice(0, 4).map(function (c) {
      return '<span class="color-dot" style="background:' + esc(c[1]) + '" title="' + esc(c[0]) + '"></span>';
    }).join('');
    return '' +
      '<article class="product-card' + (out ? ' is-out' : '') + '" data-id="' + p.id + '" data-cat="' + esc(p.cat) + '">' +
        '<div class="product-card__media">' +
          '<a href="' + pUrl(p) + '" aria-label="' + esc(p.name) + '">' +
            '<img src="' + imgUrl(p.img_path) + '" alt="' + esc(p.name) + '، ' + esc(catName(p)) + ' نمد" width="800" height="1000" loading="lazy" decoding="async">' +
          '</a>' +
          '<div class="product-card__badges">' + badgesHTML(p) + '</div>' +
          '<button class="wish-btn' + (active ? ' is-active' : '') + '" type="button" data-wishlist="' + p.id + '" aria-pressed="' + (active ? 'true' : 'false') + '" aria-label="افزودن ' + esc(p.name) + ' به علاقه‌مندی‌ها">' + ICON.heart + '</button>' +
          '<div class="product-card__quick">' +
            '<button class="quick-btn" type="button" data-quick-view="' + p.id + '">' + ICON.eye + '<span>نمایش سریع</span></button>' +
            (out ? '' : '<button class="quick-btn quick-btn--icon" type="button" data-add-to-cart="' + p.id + '" aria-label="افزودن ' + esc(p.name) + ' به سبد خرید">' + ICON.bag + '</button>') +
          '</div>' +
        '</div>' +
        '<div class="product-card__body">' +
          '<span class="product-card__cat">' + esc(catName(p)) + '</span>' +
          '<h3 class="product-card__title"><a href="' + pUrl(p) + '">' + esc(p.name) + '</a></h3>' +
          '<div class="product-card__colors">' + colors + ((p.colors || []).length > 4 ? '<span class="color-more">+' + toFa(p.colors.length - 4) + '</span>' : '') + '</div>' +
          '<div class="product-card__foot">' +
            '<div class="product-card__price">' + priceHTML(p) + '</div>' +
            '<button class="card-add" type="button" data-add-to-cart="' + p.id + '" aria-label="افزودن ' + esc(p.name) + ' به سبد خرید"' + (out ? ' disabled' : '') + '>' + (out ? ICON.bag : ICON.plus) + '</button>' +
          '</div>' +
        '</div>' +
      '</article>';
  }

  /* ---------------- cart / wishlist / compare mutations ---------------- */
  function addToCart(id, qty, size, color, opts) {
    const p = findP(id);
    if (!p) return false;
    if (!isInStock(p)) { toast('این محصول در حال حاضر ناموجود است.'); return false; }
    qty = Math.max(1, parseInt(qty, 10) || 1);
    size = size || firstAvailableSize(p);
    color = color || firstColor(p);
    const key = String(p.id) + '|' + size + '|' + color;
    const found = cart.find(function (it) { return cartKey(it) === key; });
    const maxQty = Math.max(1, Math.min(10, p.stock || 10));
    if (found) found.qty = Math.min(maxQty, found.qty + qty);
    else cart.push({ id: String(p.id), size: size, color: color, qty: Math.min(maxQty, qty) });
    saveCart();
    syncUI();
    const t = opts && opts.toast === false ? null : toast;
    if (t) t('«' + p.name + '» به سبد خرید اضافه شد.');
    return true;
  }
  function changeQty(key, delta) {
    const it = cart.find(function (x) { return cartKey(x) === key; });
    if (!it) return;
    it.qty += delta;
    const p = findP(it.id);
    const maxQty = Math.max(1, Math.min(10, (p && p.stock) || 10));
    if (it.qty > maxQty) { it.qty = maxQty; toast('حداکثر تعداد قابل سفارش این محصول ' + toFa(maxQty) + ' عدد است.'); }
    if (it.qty < 1) cart = cart.filter(function (x) { return cartKey(x) !== key; });
    saveCart();
    syncUI();
  }
  function removeFromCart(key) {
    cart = cart.filter(function (x) { return cartKey(x) !== key; });
    saveCart();
    syncUI();
    toast('محصول از سبد خرید حذف شد.');
  }
  function toggleWish(id) {
    const p = findP(id);
    if (!p) return;
    const sid = String(p.id);
    const i = wishlist.indexOf(sid);
    if (i === -1) { wishlist.push(sid); toast('«' + p.name + '» به علاقه‌مندی‌ها اضافه شد.'); }
    else { wishlist.splice(i, 1); toast('«' + p.name + '» از علاقه‌مندی‌ها حذف شد.'); }
    saveWish();
    syncUI();
  }
  function toggleCompare(id) {
    const p = findP(id);
    if (!p) return;
    const sid = String(p.id);
    const i = compareList.indexOf(sid);
    if (i === -1) {
      if (compareList.length >= 4) { toast('حداکثر ۴ محصول را می‌توانید هم‌زمان مقایسه کنید.'); return; }
      compareList.push(sid);
      toast('«' + p.name + '» به فهرست مقایسه اضافه شد.');
    } else {
      compareList.splice(i, 1);
      toast('«' + p.name + '» از فهرست مقایسه حذف شد.');
    }
    saveCompare();
    syncUI();
  }

  function calcTotals(method, withCoupon) {
    method = SHIP[method] == null ? 'post' : method;
    const subtotal = cartSubtotal();
    let discount = 0;
    const c = withCoupon !== false && coupon ? COUPONS[coupon] : null;
    if (c && c.type === 'percent' && cart.length) {
      discount = Math.min(Math.round(subtotal * c.value / 100), c.cap);
      discount = Math.round(discount / 1000) * 1000;
    }
    let ship = SHIP[method];
    let freeShip = (subtotal - discount) >= FREE_THRESHOLD;
    if (c && c.type === 'shipping' && cart.length) freeShip = true;
    if (freeShip) ship = 0;
    return { subtotal: subtotal, discount: discount, ship: ship, total: Math.max(0, subtotal - discount + ship), freeShip: freeShip, method: method };
  }

  /* ---------------- UI sync ---------------- */
  function updateCounts() {
    const n = cartCount();
    qsa('[data-cart-count]').forEach(function (el) { el.textContent = toFa(n); el.hidden = n === 0; });
    const w = wishlist.length;
    qsa('[data-wishlist-count]').forEach(function (el) { el.textContent = toFa(w); el.hidden = w === 0; });
    const c = compareList.length;
    qsa('[data-compare-count]').forEach(function (el) { el.textContent = toFa(c); el.hidden = c === 0; });
    qsa('[data-wishlist-count-text]').forEach(function (el) { el.textContent = toFa(w) + ' کالا'; });
  }
  function updateWishButtons() {
    qsa('[data-wishlist]').forEach(function (btn) {
      if (btn.closest('#wishlistDrawer') || btn.closest('[data-wishlist-grid]')) return;
      const on = wishlist.indexOf(String(btn.getAttribute('data-wishlist'))) !== -1;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  }
  function updateCompareButtons() {
    qsa('[data-compare]').forEach(function (btn) {
      const on = compareList.indexOf(String(btn.getAttribute('data-compare'))) !== -1;
      btn.classList.toggle('is-active', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      const lbl = btn.querySelector('[data-compare-label]');
      if (lbl) lbl.textContent = on ? 'در فهرست مقایسه' : 'افزودن به مقایسه';
    });
  }
  function lineHTML(p, it) {
    return '' +
      '<div class="cart-line">' +
        '<a class="cart-line__img" href="' + pUrl(p) + '" tabindex="-1" aria-hidden="true"><img src="' + imgUrl(p.img_path) + '" alt="" width="82" height="102" loading="lazy"></a>' +
        '<div class="cart-line__body">' +
          '<div class="cart-line__top">' +
            '<a class="cart-line__name" href="' + pUrl(p) + '">' + esc(p.name) + '</a>' +
            '<button class="cart-line__remove" type="button" data-cart-remove="' + esc(cartKey(it)) + '" aria-label="حذف ' + esc(p.name) + ' از سبد خرید">' + ICON.trash + '</button>' +
          '</div>' +
          '<span class="cart-line__meta">' + esc(it.color || firstColor(p)) + (it.size ? ' · سایز ' + esc(it.size) : '') + '</span>' +
          '<div class="cart-line__bottom">' +
            '<div class="qty">' +
              '<button type="button" data-cart-dec="' + esc(cartKey(it)) + '" aria-label="کاهش تعداد">' + ICON.minus + '</button>' +
              '<output aria-label="تعداد">' + toFa(it.qty) + '</output>' +
              '<button type="button" data-cart-inc="' + esc(cartKey(it)) + '" aria-label="افزایش تعداد">' + ICON.plus + '</button>' +
            '</div>' +
            '<span class="cart-line__price">' + toman(p.price * it.qty) + '</span>' +
          '</div>' +
        '</div>' +
      '</div>';
  }
  function emptyHTML(icon, title, text, href, label) {
    return '<div class="empty-state"><span class="empty-state__icon">' + icon + '</span><h3>' + title + '</h3><p>' + text + '</p>' +
      (href ? '<a class="btn btn--primary btn--sm" href="' + href + '">' + label + '</a>' : '') + '</div>';
  }
  function renderCartDrawer() {
    const body = qs('#cartDrawerBody');
    const foot = qs('#cartDrawerFoot');
    const pill = qs('#cartDrawerCount');
    if (pill) pill.textContent = toFa(cartCount()) + ' کالا';
    if (!body) return;
    if (!cart.length) {
      body.innerHTML = emptyHTML(ICON.bag, 'سبد خرید شما خالی است', 'از میان کالکشن‌های نمد انتخاب کنید و استایل خود را کامل کنید.', ROOT + 'products/index.html', 'شروع خرید');
      if (foot) foot.hidden = true;
      return;
    }
    if (foot) foot.hidden = false;
    const subtotal = cartSubtotal();
    const remain = Math.max(0, FREE_THRESHOLD - subtotal);
    const pct = Math.min(100, Math.round(subtotal / FREE_THRESHOLD * 100));
    const freeBox = '<div class="free-ship">' +
      '<div class="free-ship__text">' + (remain === 0 ? '<strong>ارسال این سفارش رایگان است.</strong><span>' + ICON.truck + '</span>' : '<span>' + toman(remain) + ' تا ارسال رایگان</span><span>ارسال رایگان</span>') + '</div>' +
      '<div class="free-ship__bar"><span style="width:' + pct + '%"></span></div>' +
      '</div>';
    body.innerHTML = freeBox + cart.map(function (it) { const p = findP(it.id); return p ? lineHTML(p, it) : ''; }).join('');
    const sum = qs('#cartDrawerSubtotal');
    if (sum) sum.textContent = toman(subtotal);
  }
  function renderWishlistDrawer() {
    const body = qs('#wishlistDrawerBody');
    const pill = qs('#wishlistDrawerCount');
    if (pill) pill.textContent = toFa(wishlist.length) + ' کالا';
    if (!body) return;
    if (!wishlist.length) {
      body.innerHTML = emptyHTML(ICON.heart, 'فهرست علاقه‌مندی‌ها خالی است', 'محصولات مورد علاقه خود را با قلب کنار تصویر ذخیره کنید تا بعداً راحت‌تر پیدایشان کنید.', ROOT + 'products/index.html', 'مشاهده محصولات');
      return;
    }
    body.innerHTML = wishlist.map(function (id) {
      const p = findP(id);
      if (!p) return '';
      const out = !isInStock(p);
      return '' +
        '<div class="cart-line">' +
          '<a class="cart-line__img" href="' + pUrl(p) + '" tabindex="-1" aria-hidden="true"><img src="' + imgUrl(p.img_path) + '" alt="" width="82" height="102" loading="lazy"></a>' +
          '<div class="cart-line__body">' +
            '<div class="cart-line__top">' +
              '<a class="cart-line__name" href="' + pUrl(p) + '">' + esc(p.name) + '</a>' +
              '<button class="cart-line__remove" type="button" data-wishlist="' + p.id + '" aria-label="حذف ' + esc(p.name) + ' از علاقه‌مندی‌ها">' + ICON.heart + '</button>' +
            '</div>' +
            '<span class="cart-line__meta">' + esc(catName(p)) + ' · ' + (out ? 'ناموجود' : toman(p.price)) + '</span>' +
            '<div class="cart-line__bottom">' +
              '<button class="btn btn--primary btn--sm" type="button" data-add-to-cart="' + p.id + '"' + (out ? ' disabled' : '') + '>' + (out ? 'ناموجود' : 'افزودن به سبد') + '</button>' +
              '<a class="link-more" href="' + pUrl(p) + '" style="font-size:.78rem">جزئیات</a>' +
            '</div>' +
          '</div>' +
        '</div>';
    }).join('');
  }
  function renderLikedPage() {
    const grid = qs('[data-wishlist-grid]');
    if (!grid) return;
    const empty = qs('[data-wishlist-empty]');
    const items = wishlist.map(findP).filter(Boolean);
    if (!items.length) {
      grid.innerHTML = '';
      if (empty) empty.hidden = false;
      return;
    }
    if (empty) empty.hidden = true;
    grid.innerHTML = items.map(cardHTML).join('');
  }

  /* ---------------- cart page ---------------- */
  function renderCartPage() {
    const host = qs('#cartPageContent');
    if (!host) return;
    if (!cart.length) {
      host.innerHTML = '<div class="cart-empty">' +
        '<span class="empty-state__icon">' + ICON.bag + '</span>' +
        '<h2>سبد خرید شما خالی است</h2>' +
        '<p>هنوز محصولی به سبد اضافه نکرده‌اید. از کالکشن‌های فصل استفاده کنید یا پرفروش‌ترین‌های نمد را ببینید.</p>' +
        '<a class="btn btn--primary" href="' + ROOT + 'products/index.html">' + ICON.arrowLeft + ' مشاهده محصولات</a>' +
        '</div>';
      return;
    }
    const totals = calcTotals('post', true);
    const rows = cart.map(function (it) {
      const p = findP(it.id);
      if (!p) return '';
      return '' +
        '<div class="cart-row">' +
          '<a class="cart-row__img" href="' + pUrl(p) + '" tabindex="-1" aria-hidden="true"><img src="' + imgUrl(p.img_path) + '" alt="" width="100" height="124" loading="lazy"></a>' +
          '<div class="cart-row__info">' +
            '<span class="cart-row__cat">' + esc(catName(p)) + '</span>' +
            '<a class="cart-row__name" href="' + pUrl(p) + '">' + esc(p.name) + '</a>' +
            '<div class="cart-row__meta">' +
              '<span><i style="background:' + esc((p.colors.find(function (c) { return c[0] === it.color; }) || ['', '#ddd'])[1]) + '"></i>' + esc(it.color || firstColor(p)) + '</span>' +
              (it.size ? '<span>سایز: ' + esc(it.size) + '</span>' : '') +
              '<span>کد ' + pCode(p) + '</span>' +
            '</div>' +
            '<div class="cart-row__actions">' +
              '<div class="qty">' +
                '<button type="button" data-cart-dec="' + esc(cartKey(it)) + '" aria-label="کاهش تعداد">' + ICON.minus + '</button>' +
                '<output aria-label="تعداد">' + toFa(it.qty) + '</output>' +
                '<button type="button" data-cart-inc="' + esc(cartKey(it)) + '" aria-label="افزایش تعداد">' + ICON.plus + '</button>' +
              '</div>' +
              '<button class="cart-line__remove" type="button" data-cart-remove="' + esc(cartKey(it)) + '" aria-label="حذف ' + esc(p.name) + '">' + ICON.trash + '</button>' +
            '</div>' +
          '</div>' +
          '<div class="cart-row__price">' +
            '<strong>' + toman(p.price * it.qty) + '</strong>' +
            '<span class="cart-row__unit">واحد: ' + toman(p.price) + '</span>' +
          '</div>' +
        '</div>';
    }).join('');
    const remain = Math.max(0, FREE_THRESHOLD - totals.subtotal);
    host.innerHTML = '' +
      '<div class="cart-layout">' +
        '<div>' +
          '<div class="cart-panel">' +
            '<div class="cart-panel__head"><span>محصول</span><span>جزئیات و تعداد</span><span>قیمت کل</span></div>' +
            rows +
          '</div>' +
          '<div style="display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:16px">' +
            '<a class="link-more" href="' + ROOT + 'products/index.html">' + ICON.arrowRight + ' ادامه خرید</a>' +
            '<span class="kicker-note">' + (remain === 0 ? 'ارسال این سفارش رایگان است.' : toman(remain) + ' تا ارسال رایگان باقی مانده است.') + '</span>' +
          '</div>' +
        '</div>' +
        '<aside class="cart-summary" aria-label="خلاصه سفارش">' +
          '<h2>خلاصه سفارش</h2>' +
          '<div class="summary-line"><span>جمع کالاها (' + toFa(cartCount()) + ' عدد)</span><strong>' + toman(totals.subtotal) + '</strong></div>' +
          (totals.discount ? '<div class="summary-line summary-line--discount"><span>تخفیف کد ' + esc(coupon) + '</span><strong>− ' + toman(totals.discount) + '</strong></div>' : '') +
          '<div class="summary-line"><span>هزینه ارسال (پیشتاز)</span><strong>' + (totals.ship === 0 ? 'رایگان' : toman(totals.ship)) + '</strong></div>' +
          '<div class="summary-line summary-line--total"><span>مبلغ قابل پرداخت</span><strong>' + toman(totals.total) + '</strong></div>' +
          '<div class="cart-summary__coupon-hint">کد تخفیف را در مرحله پرداخت وارد کنید. روش‌های ارسال در همان صفحه قابل انتخاب است.</div>' +
          '<a class="btn btn--primary btn--block btn--lg" href="' + ROOT + 'basket/invoice/index.html">' + ICON.arrowLeft + ' ادامه فرآیند خرید</a>' +
          '<div class="cart-summary__secure">' + ICON.shield + ' پرداخت امن از طریق درگاه بانکی</div>' +
        '</aside>' +
      '</div>';
  }

  /* ---------------- checkout page ---------------- */
  let orderPlaced = false;
  function selectedShipping() {
    const r = qs('input[name="shipping"]:checked');
    return r ? r.value : 'post';
  }
  function checkoutSummaryHTML(method, withCoupon) {
    const totals = calcTotals(method, withCoupon);
    const c = coupon && COUPONS[coupon];
    const freeBase = (totals.subtotal - totals.discount) >= FREE_THRESHOLD;
    let shipLabel = totals.ship === 0 ? 'رایگان' : toman(totals.ship);
    if (method !== 'pickup' && totals.ship === 0 && !freeBase && c && c.type === 'shipping') shipLabel = 'رایگان (کد تهران)';
    return {
      totals: totals,
      html: '' +
        '<div class="summary-line"><span>جمع کالاها (' + toFa(cartCount()) + ' عدد)</span><strong>' + toman(totals.subtotal) + '</strong></div>' +
        (totals.discount ? '<div class="summary-line summary-line--discount"><span>تخفیف کد ' + esc(coupon) + '</span><strong>− ' + toman(totals.discount) + '</strong></div>' : '') +
        '<div class="summary-line"><span>هزینه ارسال</span><strong>' + shipLabel + '</strong></div>' +
        '<div class="summary-line summary-line--total"><span>مبلغ قابل پرداخت</span><strong>' + toman(totals.total) + '</strong></div>'
    };
  }
  function renderCheckoutSummary() {
    const box = qs('#checkoutSummaryLines');
    if (!box) return;
    const res = checkoutSummaryHTML(selectedShipping(), true);
    box.innerHTML = res.html;
    const cmsg = qs('#couponMsg');
    const removeBtn = qs('[data-remove-coupon]');
    const input = qs('#couponInput');
    const applyBtn = qs('[data-apply-coupon]');
    if (cmsg) { cmsg.textContent = ''; cmsg.className = 'coupon-msg'; }
    if (coupon && COUPONS[coupon]) {
      if (input) { input.value = coupon; input.readOnly = true; }
      if (applyBtn) applyBtn.hidden = true;
      if (removeBtn) removeBtn.hidden = false;
      if (cmsg) { cmsg.textContent = 'کد تخفیف فعال است: ' + COUPONS[coupon].label; cmsg.className = 'coupon-msg is-ok'; }
    } else {
      coupon = null; store.set(K.coupon, null);
      if (input) { input.readOnly = false; }
      if (applyBtn) applyBtn.hidden = false;
      if (removeBtn) removeBtn.hidden = true;
    }
    const shipHint = qs('#shipFreeHint');
    if (shipHint) {
      const base = res.totals.subtotal - res.totals.discount;
      const remain = Math.max(0, FREE_THRESHOLD - base);
      shipHint.textContent = res.totals.method === 'pickup' ? 'تحویل حضوری از فروشگاه سهروردی، بدون هزینه ارسال.' :
        (remain === 0 ? 'ارسال این سفارش رایگان شد.' : toman(remain) + ' تا ارسال رایگان باقی مانده است.');
    }
  }
  function renderCheckout() {
    const host = qs('#checkoutArea');
    if (!host) return;
    if (orderPlaced) return;
    const success = qs('#orderSuccess');
    const itemsBox = qs('#checkoutItems');
    if (!cart.length) {
      host.hidden = true;
      if (success) success.hidden = true;
      let emptyBox = qs('#checkoutEmpty');
      if (!emptyBox) {
        emptyBox = document.createElement('div');
        emptyBox.id = 'checkoutEmpty';
        emptyBox.className = 'cart-empty';
        emptyBox.style.marginTop = '24px';
        host.parentNode.insertBefore(emptyBox, host);
      }
      emptyBox.hidden = false;
      emptyBox.innerHTML = '<span class="empty-state__icon">' + ICON.bag + '</span><h2>برای ثبت سفارش، سبد خرید نباید خالی باشد</h2><p>ابتدا محصولات مورد نظر خود را به سبد اضافه کنید.</p><a class="btn btn--primary" href="' + ROOT + 'products/index.html">' + ICON.arrowLeft + ' مشاهده محصولات</a>';
      return;
    }
    const emptyBox2 = qs('#checkoutEmpty');
    if (emptyBox2) emptyBox2.hidden = true;
    host.hidden = false;
    if (!itemsBox) return;
    itemsBox.innerHTML = cart.map(function (it) {
      const p = findP(it.id);
      if (!p) return '';
      return '<div class="checkout-item">' +
        '<span class="checkout-item__img"><img src="' + imgUrl(p.img_path) + '" alt="" width="52" height="64" loading="lazy"></span>' +
        '<div><div class="checkout-item__name">' + esc(p.name) + '</div><div class="checkout-item__meta">' + esc(it.color || firstColor(p)) + (it.size ? ' · سایز ' + esc(it.size) : '') + ' · ' + toFa(it.qty) + ' عدد</div></div>' +
        '<span class="checkout-item__price">' + toman(p.price * it.qty) + '</span>' +
        '</div>';
    }).join('');
    // prefill name if known demo profile
    renderCheckoutSummary();
  }
  function applyCoupon() {
    const input = qs('#couponInput');
    if (!input) return;
    const code = toEn(input.value).trim().toUpperCase().replace(/\s+/g, '');
    const msg = qs('#couponMsg');
    if (!code) { if (msg) { msg.textContent = 'کد تخفیف را وارد کنید.'; msg.className = 'coupon-msg is-err'; } return; }
    if (!COUPONS[code]) { if (msg) { msg.textContent = 'این کد تخفیف معتبر نیست. کدهای نمایشی: NAMAD10 یا TEHRAN'; msg.className = 'coupon-msg is-err'; } return; }
    coupon = code;
    saveCoupon();
    renderCheckoutSummary();
    toast('کد تخفیف اعمال شد.');
  }
  function removeCoupon() {
    coupon = null;
    saveCoupon();
    const input = qs('#couponInput');
    if (input) input.value = '';
    renderCheckoutSummary();
    toast('کد تخفیف حذف شد.');
  }

  /* ---------------- compare page ---------------- */
  function renderComparePage() {
    const host = qs('#compareArea');
    if (!host) return;
    const clearBtn = qs('[data-compare-clear]');
    const items = compareList.map(findP).filter(Boolean);
    if (clearBtn) clearBtn.hidden = !items.length;
    if (!items.length) {
      host.innerHTML = '<div class="compare-empty">' +
        '<span class="empty-state__icon">' + ICON.compare + '</span>' +
        '<h2>فهرست مقایسه خالی است</h2>' +
        '<p>از کارت یا صفحه محصولات، گزینه «افزودن به مقایسه» را انتخاب کنید تا حداکثر چهار محصول را کنار هم بسنجید.</p>' +
        '<a class="btn btn--primary" href="' + ROOT + 'products/index.html">' + ICON.arrowLeft + ' مشاهده محصولات</a>' +
        '</div>';
      return;
    }
    const inStock = items.filter(isInStock);
    const minPrice = inStock.length ? Math.min.apply(null, inStock.map(function (p) { return p.price; })) : -1;
    const maxSales = Math.max.apply(null, items.map(function (p) { return p.sales || 0; }));
    function specOf(p, label) {
      const s = (p.specs || []).find(function (x) { return x[0].indexOf(label) !== -1; });
      return s ? s[1] : 'ثبت نشده';
    }
    function head(p) {
      return '<th scope="col"><div class="compare-head">' +
        '<button class="compare-head__remove" type="button" data-compare="' + p.id + '" aria-label="حذف ' + esc(p.name) + ' از مقایسه">' + ICON.close + '</button>' +
        '<a class="compare-head__img" href="' + pUrl(p) + '"><img src="' + imgUrl(p.img_path) + '" alt="' + esc(p.name) + '" width="120" height="150" loading="lazy"></a>' +
        '<a class="compare-head__name" href="' + pUrl(p) + '">' + esc(p.name) + '</a>' +
        '</div></th>';
    }
    const headRow = '<tr><td style="background:var(--bg-2);font-weight:700;color:var(--muted);font-size:.78rem">محصول</td>' + items.map(head).join('') + '</tr>';
    function row(label, fn, bestFn) {
      return '<tr><th scope="row">' + label + '</th>' + items.map(function (p) {
        return '<td' + (bestFn && bestFn(p) ? ' class="is-best"' : '') + '>' + fn(p) + '</td>';
      }).join('') + '</tr>';
    }
    const priceRow = row('قیمت', function (p) {
      return isInStock(p) ? '<strong>' + toman(p.price) + '</strong>' + (p.old > p.price ? '<div class="price-old">' + toman(p.old) + '</div>' : '') : '<span class="price-out">ناموجود</span>';
    }, function (p) { return isInStock(p) && p.price === minPrice; });
    const catRow = row('دسته‌بندی', function (p) { return esc(catName(p)); });
    const fabricRow = row('جنس', function (p) { return esc(specOf(p, 'جنس') !== 'ثبت نشده' ? specOf(p, 'جنس') : specOf(p, 'پارچه')); });
    const formRow = row('فرم و ویژگی', function (p) { return esc(specOf(p, 'فرم') !== 'ثبت نشده' ? specOf(p, 'فرم') : (p.specs && p.specs[1] ? p.specs[1][1] : 'ثبت نشده')); });
    const sizesRow = row('سایزها', function (p) { return toFa((p.sizes || []).join('، ')); });
    const colorsRow = row('رنگ‌ها', function (p) {
      return '<span style="display:inline-flex;gap:5px;flex-wrap:wrap;vertical-align:middle">' + (p.colors || []).map(function (c) {
        return '<span class="color-dot" style="width:15px;height:15px;background:' + esc(c[1]) + '" title="' + esc(c[0]) + '"></span>';
      }).join('') + '</span><span style="display:block;font-size:.76rem;color:var(--muted);margin-top:4px">' + esc((p.colors || []).map(function (c) { return c[0]; }).join('، ')) + '</span>';
    });
    const stockRow = row('موجودی', function (p) { return isInStock(p) ? '<span class="status-chip">موجود</span>' : '<span class="status-chip status-chip--red">ناموجود</span>'; });
    const salesRow = row('محبوبیت (امتیاز فروش)', function (p) { return toFa(p.sales || 0) + ' از ۱۰۰'; }, function (p) { return (p.sales || 0) === maxSales; });
    const actionRow = row('خرید', function (p) {
      return '<button class="btn btn--primary btn--sm" type="button" data-add-to-cart="' + p.id + '"' + (!isInStock(p) ? ' disabled' : '') + '>' + (isInStock(p) ? 'افزودن به سبد' : 'ناموجود') + '</button>';
    });
    const bodyRows = priceRow + catRow + fabricRow + formRow + sizesRow + colorsRow + stockRow + salesRow + actionRow;
    host.innerHTML = '<div class="compare-wrap"><table class="compare-table"><thead>' + headRow + '</thead><tbody>' + bodyRows + '</tbody></table></div>' +
      '<p class="kicker-note" style="margin-top:12px">قیمت کمتر و امتیاز فروش بالاتر در هر ستون با رنگ سبز مشخص شده است.</p>';
  }

  /* ---------------- shop listing ---------------- */
  const shopState = { cats: [], colors: [], sizes: [], min: null, max: null, onlyStock: false, saleOnly: false, q: '', sort: 'default', limit: 12 };
  let shopGrid = null, shopCards = [], shopEligible = [], filterOpen = false;
  function matchCatsFromGrid() {
    if (!shopGrid) return [];
    const mode = shopGrid.getAttribute('data-shop-mode') || 'all';
    if (mode === 'all') return null;
    return (shopGrid.getAttribute('data-shop-cats') || '').split(',').map(function (s) { return s.trim(); }).filter(Boolean);
  }
  function shopBase() {
    const cats = matchCatsFromGrid();
    if (!cats) return PRODUCTS.slice();
    return PRODUCTS.filter(function (p) { return cats.indexOf(p.cat) !== -1; });
  }
  function shopFilter() {
    let list = shopEligible.slice();
    if (shopState.cats.length) list = list.filter(function (p) { return shopState.cats.indexOf(p.cat) !== -1; });
    if (shopState.onlyStock) list = list.filter(isInStock);
    if (shopState.saleOnly) list = list.filter(function (p) { return p.old > p.price; });
    if (shopState.sizes.length) list = list.filter(function (p) { return (p.sizes || []).some(function (s) { return shopState.sizes.indexOf(s) !== -1 && (p.sold || []).indexOf(s) === -1; }); });
    if (shopState.colors.length) list = list.filter(function (p) { return (p.colors || []).some(function (c) { return shopState.colors.indexOf(c[0]) !== -1; }); });
    if (shopState.min != null) list = list.filter(function (p) { return isInStock(p) && p.price >= shopState.min; });
    if (shopState.max != null) list = list.filter(function (p) { return isInStock(p) && p.price <= shopState.max; });
    if (shopState.q) {
      const terms = norm(shopState.q).split(' ').filter(Boolean);
      if (terms.length) list = list.filter(function (p) {
        const hay = norm(p.name + ' ' + catName(p) + ' ' + p.short + ' ' + p.slug.replace(/-/g, ' ') + ' ' + p.id);
        return terms.every(function (t) { return hay.indexOf(t) !== -1; });
      });
    }
    const s = shopState.sort;
    if (s === 'best') list.sort(function (a, b) { return (b.sales || 0) - (a.sales || 0); });
    else if (s === 'new') list.sort(function (a, b) { return String(b.added || '').localeCompare(String(a.added || '')) || b.id - a.id; });
    else if (s === 'cheap') list.sort(function (a, b) { return (isInStock(a) ? a.price : Infinity) - (isInStock(b) ? b.price : Infinity); });
    else if (s === 'expensive') list.sort(function (a, b) { return (isInStock(b) ? b.price : -1) - (isInStock(a) ? a.price : -1); });
    else if (s === 'discount') list.sort(function (a, b) { return discountPct(b) - discountPct(a); });
    return list;
  }
  function activeChipsHTML() {
    const chips = [];
    shopState.cats.forEach(function (c) { const cat = CATS.find(function (x) { return x.key === c; }); chips.push({ type: 'cat', value: c, label: cat ? cat.name : c }); });
    shopState.colors.forEach(function (c) { chips.push({ type: 'color', value: c, label: 'رنگ ' + c }); });
    shopState.sizes.forEach(function (s) { chips.push({ type: 'size', value: s, label: 'سایز ' + s }); });
    if (shopState.onlyStock) chips.push({ type: 'stock', value: '1', label: 'فقط کالاهای موجود' });
    if (shopState.saleOnly) chips.push({ type: 'sale', value: '1', label: 'فقط تخفیف‌دارها' });
    if (shopState.min != null) chips.push({ type: 'min', value: String(shopState.min), label: 'از ' + toman(shopState.min) });
    if (shopState.max != null) chips.push({ type: 'max', value: String(shopState.max), label: 'تا ' + toman(shopState.max) });
    if (shopState.q) chips.push({ type: 'q', value: shopState.q, label: 'جستجو: ' + shopState.q });
    if (!chips.length) return '';
    return chips.map(function (ch) {
      return '<button class="filter-chip" type="button" data-chip-type="' + ch.type + '" data-chip-value="' + esc(ch.value) + '">' + esc(ch.label) + ICON.close + '</button>';
    }).join('') + '<button class="filter-clear" type="button" data-clear-filters>حذف همه فیلترها</button>';
  }
  function renderShop() {
    if (!shopGrid) return;
    const list = shopFilter();
    const visibleIds = {};
    list.slice(0, shopState.limit).forEach(function (p) { visibleIds[String(p.id)] = true; });
    // order cards
    const map = {};
    shopCards.forEach(function (el) { map[el.getAttribute('data-id')] = el; });
    list.forEach(function (p) { const el = map[String(p.id)]; if (el) shopGrid.appendChild(el); });
    shopCards.forEach(function (el) {
      el.classList.toggle('is-filtered', !visibleIds[el.getAttribute('data-id')]);
    });
    const total = list.length;
    const shown = Math.min(total, shopState.limit);
    const countEl = qs('[data-shop-count]');
    if (countEl) countEl.innerHTML = total ? 'نمایش <strong>' + toFa(shown) + '</strong> از <strong>' + toFa(total) + '</strong> محصول' : '';
    const chips = qs('[data-active-filters]');
    if (chips) chips.innerHTML = activeChipsHTML();
    const more = qs('[data-load-more]');
    if (more) more.hidden = shown >= total;
    let noRes = qs('#noResults');
    if (!noRes) {
      noRes = document.createElement('div');
      noRes.id = 'noResults';
      noRes.className = 'no-results';
      shopGrid.appendChild(noRes);
    }
    if (!total) {
      noRes.hidden = false;
      noRes.innerHTML = '<h3>محصولی با این مشخصات پیدا نشد</h3><p>فیلترها را تغییر دهید یا عبارت دیگری جستجو کنید.</p><button class="btn btn--outline btn--sm" type="button" data-clear-filters>پاک کردن فیلترها</button>';
    } else {
      noRes.hidden = true;
    }
  }
  function readShopControls() {
    if (!shopGrid) return;
    shopState.cats = qsa('input[name="cat"]:checked').map(function (i) { return i.value; });
    shopState.colors = qsa('input[name="color"]:checked').map(function (i) { return i.value; });
    shopState.sizes = qsa('input[name="size"]:checked').map(function (i) { return i.value; });
    const minEl = qs('#priceMin'), maxEl = qs('#priceMax');
    shopState.min = minEl && minEl.value.trim() !== '' ? toEn(minEl.value).replace(/[^\d]/g, '') * 1 : null;
    shopState.max = maxEl && maxEl.value.trim() !== '' ? toEn(maxEl.value).replace(/[^\d]/g, '') * 1 : null;
    if (shopState.min != null && shopState.max != null && shopState.min > shopState.max) { const t = shopState.min; shopState.min = shopState.max; shopState.max = t; }
    const os = qs('#onlyStock');
    shopState.onlyStock = !!(os && os.checked);
    const si = qs('#shopSearch');
    shopState.q = si ? si.value.trim() : '';
    const so = qs('#shopSort');
    shopState.sort = so ? so.value : 'default';
  }
  function clearShopFilters(keepQuery) {
    qsa('input[name="cat"],input[name="color"],input[name="size"]').forEach(function (i) { i.checked = false; });
    const minEl = qs('#priceMin'), maxEl = qs('#priceMax');
    if (minEl) minEl.value = '';
    if (maxEl) maxEl.value = '';
    const os = qs('#onlyStock'); if (os) os.checked = false;
    if (!keepQuery) { const si = qs('#shopSearch'); if (si) si.value = ''; }
    const so = qs('#shopSort'); if (so) so.value = 'default';
    shopState.saleOnly = false;
    shopState.limit = 12;
    readShopControls();
    renderShop();
  }
  function setFilterOpen(open) {
    const sidebar = qs('#shopSidebar');
    const ov = qs('#filterOverlay');
    if (!sidebar) return;
    filterOpen = open;
    sidebar.classList.toggle('is-open', open);
    if (ov) { if (open) { ov.hidden = false; requestAnimationFrame(function () { ov.classList.add('is-open'); }); } else { ov.classList.remove('is-open'); setTimeout(function () { if (!filterOpen) ov.hidden = true; }, 320); } }
    if (open) document.body.classList.add('no-scroll'); else if (!layers.length) document.body.classList.remove('no-scroll');
  }
  function initShop() {
    shopGrid = qs('[data-shop-grid]');
    if (!shopGrid) return;
    shopEligible = shopBase();
    shopCards = qsa('.product-card', shopGrid);
    const params = new URLSearchParams(location.search);
    const q = params.get('q');
    if (q) { const si = qs('#shopSearch'); if (si) si.value = q; }
    readShopControls();
    if (params.get('sale')) { shopState.saleOnly = true; shopState.sort = 'discount'; const so0 = qs('#shopSort'); if (so0) so0.value = 'discount'; }
    shopState.limit = 12;
    // wire inputs
    qsa('input[name="cat"],input[name="size"],input[name="color"]').forEach(function (i) {
      i.addEventListener('change', function () { shopState.limit = 12; readShopControls(); renderShop(); });
    });
    const os = qs('#onlyStock'); if (os) os.addEventListener('change', function () { shopState.limit = 12; readShopControls(); renderShop(); });
    const so = qs('#shopSort'); if (so) so.addEventListener('change', function () { readShopControls(); renderShop(); });
    const si = qs('#shopSearch');
    if (si) si.addEventListener('input', debounce(function () { shopState.limit = 12; readShopControls(); renderShop(); }, 160));
    const applyPrice = function () { shopState.limit = 12; readShopControls(); renderShop(); };
    const minEl = qs('#priceMin'), maxEl = qs('#priceMax');
    [minEl, maxEl].forEach(function (el) { if (el) el.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); applyPrice(); } }); });
    const applyBtn = qs('[data-apply-price]'); if (applyBtn) applyBtn.addEventListener('click', applyPrice);
    const more = qs('[data-load-more]');
    if (more) more.addEventListener('click', function () { shopState.limit += 12; renderShop(); });
    const ft = qs('[data-open-filters]'); if (ft) ft.addEventListener('click', function () { setFilterOpen(true); });
    const fc = qs('[data-close-filters]'); if (fc) fc.addEventListener('click', function () { setFilterOpen(false); });
    const fov = qs('#filterOverlay'); if (fov) fov.addEventListener('click', function () { setFilterOpen(false); });
    renderShop();
  }

  /* ---------------- product page ---------------- */
  function initProductPage() {
    const rootEl = qs('[data-product]');
    if (!rootEl) return;
    const id = rootEl.getAttribute('data-product');
    const p = findP(id);
    if (!p) return;
    const out = !isInStock(p);
    // gallery
    const main = qs('#galleryMain');
    const mainImg = qs('#galleryMainImg');
    const caption = qs('#galleryCaption');
    const zoomBtn = qs('#zoomBtn');
    const thumbs = qsa('[data-gallery-thumb]');
    function setZoom(on) {
      if (!main) return;
      main.classList.toggle('is-zoomed', on);
      if (zoomBtn) {
        zoomBtn.setAttribute('aria-pressed', on ? 'true' : 'false');
        const lbl = zoomBtn.querySelector('span');
        if (lbl) lbl.textContent = on ? 'بستن بزرگ‌نمایی' : 'بزرگ‌نمایی تصویر';
      }
      if (!on && mainImg) mainImg.style.transformOrigin = 'center center';
      if (on && mainImg) mainImg.style.transformOrigin = '50% 50%';
    }
    if (main && mainImg) {
      main.addEventListener('click', function (e) {
        if (e.target.closest('.gallery-zoom-btn')) return;
        setZoom(!main.classList.contains('is-zoomed'));
        if (main.classList.contains('is-zoomed') && e.clientX != null && e.pointerType !== 'touch') {
          const r = main.getBoundingClientRect();
          mainImg.style.transformOrigin = ((e.clientX - r.left) / r.width * 100) + '% ' + ((e.clientY - r.top) / r.height * 100) + '%';
        }
      });
      main.addEventListener('mousemove', function (e) {
        if (!main.classList.contains('is-zoomed')) return;
        const r = main.getBoundingClientRect();
        const x = Math.max(0, Math.min(100, (e.clientX - r.left) / r.width * 100));
        const y = Math.max(0, Math.min(100, (e.clientY - r.top) / r.height * 100));
        mainImg.style.transformOrigin = x + '% ' + y + '%';
      });
    }
    if (zoomBtn) zoomBtn.addEventListener('click', function (e) { e.stopPropagation(); setZoom(!main.classList.contains('is-zoomed')); });
    thumbs.forEach(function (t) {
      t.addEventListener('click', function () {
        const src = t.getAttribute('data-src');
        if (!src || !mainImg) return;
        setZoom(false);
        mainImg.src = src;
        mainImg.alt = t.getAttribute('data-alt') || p.name;
        if (caption) caption.textContent = t.getAttribute('data-caption') || '';
        thumbs.forEach(function (x) { x.setAttribute('aria-pressed', x === t ? 'true' : 'false'); });
      });
    });
    // variants
    let selectedSize = firstAvailableSize(p);
    let selectedColor = firstColor(p);
    const sizeVal = qs('[data-selected-size]');
    const colorVal = qs('[data-selected-color]');
    function syncSizeLabel() { if (sizeVal) sizeVal.textContent = selectedSize || 'انتخاب کنید'; }
    function syncColorLabel() { if (colorVal) colorVal.textContent = selectedColor || 'انتخاب کنید'; }
    syncSizeLabel(); syncColorLabel();
    qsa('[data-size]', rootEl).forEach(function (btn) {
      btn.addEventListener('click', function () {
        if (btn.disabled) return;
        selectedSize = btn.getAttribute('data-size');
        qsa('[data-size]', rootEl).forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        syncSizeLabel();
        const err = qs('#optionError'); if (err) err.textContent = '';
      });
    });
    qsa('[data-color]', rootEl).forEach(function (btn) {
      btn.addEventListener('click', function () {
        selectedColor = btn.getAttribute('data-color');
        qsa('[data-color]', rootEl).forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        syncColorLabel();
      });
    });
    // qty + add
    const qtyBox = qs('[data-product-qty]');
    const qtyOut = qtyBox ? qtyBox.querySelector('output') : null;
    let qty = 1;
    function setQty(n) { qty = Math.max(1, Math.min(Math.max(1, Math.min(10, p.stock || 10)), n)); if (qtyOut) qtyOut.textContent = toFa(qty); }
    const inc = qs('[data-product-inc]'), dec = qs('[data-product-dec]');
    if (inc) inc.addEventListener('click', function () { setQty(qty + 1); });
    if (dec) dec.addEventListener('click', function () { setQty(qty - 1); });
    const addBtn = qs('[data-product-add]');
    if (addBtn) addBtn.addEventListener('click', function () {
      if (out) return;
      if (!selectedSize) { const err = qs('#optionError'); if (err) err.textContent = 'لطفاً ابتدا سایز مورد نظر را انتخاب کنید.'; return; }
      addToCart(p.id, qty, selectedSize, selectedColor);
    });
  }

  /* ---------------- quick view ---------------- */
  function quickViewHTML(p) {
    const out = !isInStock(p);
    const sizes = (p.sizes || []).map(function (s) {
      const sold = (p.sold || []).indexOf(s) !== -1;
      return '<button class="size-option" type="button" data-qv-size="' + esc(s) + '" aria-pressed="' + (s === firstAvailableSize(p) ? 'true' : 'false') + '"' + (sold || out ? ' disabled' : '') + '>' + esc(s) + '</button>';
    }).join('');
    const colors = (p.colors || []).map(function (c) {
      return '<button class="swatch" type="button" data-qv-color="' + esc(c[0]) + '" style="background:' + esc(c[1]) + '" aria-pressed="' + (c[0] === firstColor(p) ? 'true' : 'false') + '" aria-label="رنگ ' + esc(c[0]) + '" title="' + esc(c[0]) + '"></button>';
    }).join('');
    const price = out ? '<strong>ناموجود</strong>' :
      '<strong>' + toman(p.price) + '</strong>' + (p.old > p.price ? '<del>' + toman(p.old) + '</del><span class="badge badge--sale">' + toFa(discountPct(p)) + '٪ تخفیف</span>' : '');
    return '' +
      '<div class="quick-view">' +
        '<div class="quick-view__media"><img src="' + imgUrl(p.img_path) + '" alt="' + esc(p.name) + '، ' + esc(catName(p)) + ' نمد" width="800" height="1000"></div>' +
        '<div class="quick-view__body">' +
          '<span class="product-info__cat">' + esc(catName(p)) + '</span>' +
          '<h2 id="quickViewTitle">' + esc(p.name) + '</h2>' +
          '<div class="post-meta"><span>کد محصول: ' + pCode(p) + '</span><span class="dot"></span><span>' + (out ? 'ناموجود' : 'موجود در انبار') + '</span></div>' +
          '<p class="quick-view__desc">' + esc(p.short) + '</p>' +
          '<div class="quick-view__price">' + price + '</div>' +
          '<div class="option-group">' +
            '<div class="option-group__head"><label>رنگ</label><span data-qv-color-label>' + esc(firstColor(p)) + '</span></div>' +
            '<div class="swatches">' + colors + '</div>' +
          '</div>' +
          '<div class="option-group">' +
            '<div class="option-group__head"><label>سایز</label><span data-qv-size-label>' + esc(firstAvailableSize(p)) + '</span></div>' +
            '<div class="size-options">' + sizes + '</div>' +
          '</div>' +
          '<div class="product-buy" style="margin-top:6px">' +
            '<div class="qty qty--lg">' +
              '<button type="button" data-qv-dec aria-label="کاهش تعداد">' + ICON.minus + '</button>' +
              '<output data-qv-qty aria-label="تعداد">۱</output>' +
              '<button type="button" data-qv-inc aria-label="افزایش تعداد">' + ICON.plus + '</button>' +
            '</div>' +
            '<button class="btn btn--primary" type="button" data-qv-add' + (out ? ' disabled' : '') + '>' + (out ? 'ناموجود' : ICON.bag + ' افزودن به سبد خرید') + '</button>' +
          '</div>' +
          '<div class="quick-view__links">' +
            '<a href="' + pUrl(p) + '">' + ICON.arrowLeft + ' مشاهده صفحه کامل محصول</a>' +
            '<button type="button" data-compare="' + p.id + '" aria-pressed="false">' + ICON.compare + ' <span data-compare-label>افزودن به مقایسه</span></button>' +
          '</div>' +
        '</div>' +
      '</div>';
  }
  function openQuick(id) {
    const p = findP(id);
    const modal = qs('#quickView');
    const host = qs('#quickViewContent');
    if (!p || !modal || !host) return;
    host.innerHTML = quickViewHTML(p);
    modal.setAttribute('data-id', p.id);
    modal.setAttribute('data-size', firstAvailableSize(p));
    modal.setAttribute('data-color', firstColor(p));
    modal.setAttribute('data-qty', '1');
    openLayer(modal, {});
    updateCompareButtons();
  }

  /* ---------------- lightbox ---------------- */
  let lbIndex = -1;
  function lightboxItems() { return qsa('[data-lightbox]').filter(function (el) { return !el.hidden && !el.classList.contains('is-filtered'); }); }
  function lightboxShow(i) {
    const items = lightboxItems();
    if (!items.length) return;
    const lb = qs('#lightbox');
    if (!lb) return;
    lbIndex = (i % items.length + items.length) % items.length;
    const el = items[lbIndex];
    const img = qs('#lightboxImg');
    const title = qs('#lightboxTitle');
    const meta = qs('#lightboxMeta');
    if (img) { img.src = el.getAttribute('data-src') || el.getAttribute('data-full'); img.alt = el.getAttribute('data-alt') || ''; }
    if (title) title.textContent = el.getAttribute('data-title') || '';
    if (meta) meta.textContent = el.getAttribute('data-caption') || (toFa(lbIndex + 1) + ' از ' + toFa(items.length));
  }
  function openLightbox(el) {
    const items = lightboxItems();
    const idx = items.indexOf(el);
    lightboxShow(idx === -1 ? 0 : idx);
    openLayer(qs('#lightbox'), { overlay: false, lightbox: true });
  }
  function lightboxStep(dir) {
    const lb = qs('#lightbox');
    if (!lb) return;
    const items = lightboxItems();
    if (!items.length) return;
    lbIndex = ((lbIndex + dir) % items.length + items.length) % items.length;
    lightboxShow(lbIndex);
  }
  function initGallery() {
    const lb = qs('#lightbox');
    if (lb) {
      const prev = lb.querySelector('[data-lb-prev]'), next = lb.querySelector('[data-lb-next]');
      if (prev) prev.addEventListener('click', function () { lightboxStep(-1); });
      if (next) next.addEventListener('click', function () { lightboxStep(1); });
      lb.addEventListener('click', function (e) { if (e.target === lb) closeLayer(lb); });
    }
    qsa('[data-gallery-filter]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        const cat = btn.getAttribute('data-gallery-filter');
        qsa('[data-gallery-filter]').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        qsa('.gallery-item').forEach(function (it) {
          it.classList.toggle('is-filtered', cat !== 'all' && it.getAttribute('data-cat') !== cat);
          it.hidden = cat !== 'all' && it.getAttribute('data-cat') !== cat;
        });
      });
    });
  }

  /* ---------------- hero slider ---------------- */
  function initHero() {
    const hero = qs('[data-hero]');
    if (!hero) return;
    const slides = qsa('.hero-slide', hero);
    if (slides.length < 2) return;
    const dots = qsa('[data-hero-go]', hero);
    const counter = qs('[data-hero-current]', hero);
    let idx = 0, timer = null, paused = false;
    function show(i, user) {
      idx = (i + slides.length) % slides.length;
      slides.forEach(function (s, n) {
        const on = n === idx;
        s.classList.toggle('is-active', on);
        s.setAttribute('aria-hidden', on ? 'false' : 'true');
        const link = s.querySelector('a, button'); if (link) link.tabIndex = on ? 0 : -1;
      });
      dots.forEach(function (d, n) { d.classList.toggle('is-active', n === idx); d.setAttribute('aria-current', n === idx ? 'true' : 'false'); });
      if (counter) counter.textContent = toFa(pad2(idx + 1));
      if (user) restart();
    }
    function start() {
      if (REDUCED) return;
      stop();
      timer = setInterval(function () { if (!paused && !document.hidden) show(idx + 1); }, 6500);
    }
    function stop() { if (timer) clearInterval(timer); timer = null; }
    function restart() { stop(); start(); }
    hero.querySelectorAll('[data-hero-prev]').forEach(function (b) { b.addEventListener('click', function () { show(idx - 1, true); }); });
    hero.querySelectorAll('[data-hero-next]').forEach(function (b) { b.addEventListener('click', function () { show(idx + 1, true); }); });
    dots.forEach(function (d, n) { d.addEventListener('click', function () { show(n, true); }); });
    hero.addEventListener('mouseenter', function () { paused = true; });
    hero.addEventListener('mouseleave', function () { paused = false; });
    hero.addEventListener('focusin', function () { paused = true; });
    hero.addEventListener('focusout', function () { paused = false; });
    show(0);
    start();
  }

  /* ---------------- countdown ---------------- */
  function initCountdown() {
    const box = qs('[data-countdown]');
    if (!box) return;
    const days = parseFloat(box.getAttribute('data-days') || '2');
    const hours = parseFloat(box.getAttribute('data-hours') || '8');
    const target = Date.now() + (days * 24 + hours) * 3600 * 1000;
    const dEl = qs('[data-cd-d]', box), hEl = qs('[data-cd-h]', box), mEl = qs('[data-cd-m]', box), sEl = qs('[data-cd-s]', box);
    function tick() {
      let diff = Math.max(0, Math.floor((target - Date.now()) / 1000));
      const d = Math.floor(diff / 86400); diff -= d * 86400;
      const h = Math.floor(diff / 3600); diff -= h * 3600;
      const m = Math.floor(diff / 60); const s = diff - m * 60;
      if (dEl) dEl.textContent = toFa(pad2(d));
      if (hEl) hEl.textContent = toFa(pad2(h));
      if (mEl) mEl.textContent = toFa(pad2(m));
      if (sEl) sEl.textContent = toFa(pad2(s));
    }
    tick();
    setInterval(tick, 1000);
  }

  /* ---------------- mega menu + mobile menu ---------------- */
  function initHeader() {
    const header = qs('#siteHeader');
    if (header) {
      const onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > 8); };
      onScroll();
      window.addEventListener('scroll', onScroll, { passive: true });
    }
    const megaBtn = qs('#megaToggle'), megaPanel = qs('#megaPanel'), megaWrap = qs('.mega-wrap');
    let megaTimer = null;
    function setMega(open) {
      if (!megaBtn || !megaPanel) return;
      megaBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      megaPanel.hidden = !open;
      if (open) megaPanel.classList.add('is-open'); else megaPanel.classList.remove('is-open');
    }
    if (megaBtn && megaPanel) {
      megaBtn.addEventListener('click', function (e) { e.stopPropagation(); setMega(megaPanel.hidden); });
      const desktop = window.matchMedia('(min-width: 1025px) and (hover: hover)');
      if (megaWrap) {
        megaWrap.addEventListener('mouseenter', function () { if (!desktop.matches) return; clearTimeout(megaTimer); megaTimer = setTimeout(function () { setMega(true); }, 90); });
        megaWrap.addEventListener('mouseleave', function () { if (!desktop.matches) return; clearTimeout(megaTimer); megaTimer = setTimeout(function () { setMega(false); }, 180); });
      }
      document.addEventListener('click', function (e) { if (!megaWrap || !megaWrap.contains(e.target)) setMega(false); });
      document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !megaPanel.hidden) { setMega(false); megaBtn.focus(); } });
    }
  }

  /* ---------------- search ---------------- */
  let searchActive = -1;
  function searchIndex() {
    return PRODUCTS.map(function (p) { return { p: p, text: norm(p.name + ' ' + catName(p) + ' ' + p.short + ' ' + p.slug.replace(/-/g, ' ') + ' ' + p.id) }; });
  }
  const SEARCH_IDX = searchIndex();
  function searchResults(q) {
    const terms = norm(q).split(' ').filter(Boolean);
    if (!terms.length) return [];
    const scored = [];
    SEARCH_IDX.forEach(function (row) {
      if (!terms.every(function (t) { return row.text.indexOf(t) !== -1; })) return;
      const n = norm(row.p.name);
      let score = 0;
      if (n.indexOf(terms[0]) === 0) score += 30; else if (n.indexOf(terms[0]) !== -1) score += 18;
      if (terms.every(function (t) { return n.indexOf(t) !== -1; })) score += 20;
      score += (row.p.sales || 0) / 10;
      scored.push({ p: row.p, score: score });
    });
    scored.sort(function (a, b) { return b.score - a.score; });
    return scored.map(function (x) { return x.p; });
  }
  function searchResultHTML(p) {
    const out = !isInStock(p);
    return '<a class="search-result" data-search-result href="' + pUrl(p) + '">' +
      '<span class="search-result__img"><img src="' + imgUrl(p.img_path) + '" alt="" width="62" height="76" loading="lazy"></span>' +
      '<span><span class="search-result__name">' + esc(p.name) + '</span><span class="search-result__meta">' + esc(catName(p)) + ' · کد ' + pCode(p) + '</span></span>' +
      '<span class="search-result__price">' + (out ? 'ناموجود' : toman(p.price)) + '</span>' +
      '</a>';
  }
  function renderSearch() {
    const input = qs('#searchInput');
    const box = qs('#searchResults');
    const all = qs('#searchAll');
    const hint = qs('#searchHint');
    if (!input || !box) return;
    const q = input.value.trim();
    searchActive = -1;
    if (!q) {
      if (hint) hint.hidden = false;
      const top = PRODUCTS.slice().sort(function (a, b) { return (b.sales || 0) - (a.sales || 0); }).slice(0, 4);
      box.innerHTML = '<div class="search-section-title">پرفروش‌ترین‌های نمد</div>' + top.map(searchResultHTML).join('');
      if (all) { all.hidden = false; all.href = ROOT + 'products/index.html'; all.querySelector('[data-search-all-label]').textContent = 'مشاهده همه محصولات'; }
      return;
    }
    if (hint) hint.hidden = true;
    const res = searchResults(q);
    if (!res.length) {
      box.innerHTML = '<div class="search-empty">محصولی با عبارت «' + esc(q) + '» پیدا نشد. عبارت کوتاه‌تری امتحان کنید یا همه محصولات را ببینید.</div>';
      if (all) { all.hidden = false; all.href = ROOT + 'products/index.html?q=' + encodeURIComponent(q); all.querySelector('[data-search-all-label]').textContent = 'جستجو در همه محصولات'; }
      return;
    }
    box.innerHTML = res.slice(0, 7).map(searchResultHTML).join('');
    if (all) {
      all.hidden = false;
      all.href = ROOT + 'products/index.html?q=' + encodeURIComponent(q);
      all.querySelector('[data-search-all-label]').textContent = 'نمایش همه ' + toFa(res.length) + ' نتیجه برای «' + q + '»';
    }
  }
  function openSearch() {
    const ov = qs('#searchOverlay');
    if (!ov) return;
    openLayer(ov, { overlay: false });
    const input = qs('#searchInput');
    if (input) { input.value = ''; }
    renderSearch();
  }
  function initSearch() {
    const ov = qs('#searchOverlay');
    const input = qs('#searchInput');
    const form = qs('#searchForm');
    if (!ov || !input) return;
    input.addEventListener('input', debounce(renderSearch, 120));
    input.addEventListener('keydown', function (e) {
      const items = qsa('[data-search-result]', ov);
      if (e.key === 'ArrowDown') { if (!items.length) return; e.preventDefault(); searchActive = (searchActive + 1) % items.length; }
      else if (e.key === 'ArrowUp') { if (!items.length) return; e.preventDefault(); searchActive = (searchActive - 1 + items.length) % items.length; }
      else { if (e.key === 'Enter' && searchActive >= 0 && items[searchActive]) { e.preventDefault(); location.href = items[searchActive].href; } return; }
      items.forEach(function (it, n) { it.classList.toggle('is-active', n === searchActive); });
      if (items[searchActive]) items[searchActive].scrollIntoView({ block: 'nearest' });
    });
    if (form) form.addEventListener('submit', function (e) {
      e.preventDefault();
      const items = qsa('[data-search-result]', ov);
      if (searchActive >= 0 && items[searchActive]) { location.href = items[searchActive].href; return; }
      const q = input.value.trim();
      closeLayer(ov);
      location.href = ROOT + 'products/index.html' + (q ? '?q=' + encodeURIComponent(q) : '');
    });
    ov.addEventListener('click', function (e) {
      const chip = e.target.closest('[data-search-chip]');
      if (chip) { input.value = chip.getAttribute('data-search-chip'); renderSearch(); input.focus(); }
    });
  }

  /* ---------------- auth / otp demo ---------------- */
  function initAuth() {
    const tabs = qsa('[data-auth-tab]');
    if (!tabs.length) return;
    tabs.forEach(function (tab) {
      tab.addEventListener('click', function () {
        const target = tab.getAttribute('data-auth-tab');
        tabs.forEach(function (t) { t.setAttribute('aria-selected', t === tab ? 'true' : 'false'); });
        qsa('[data-auth-panel]').forEach(function (panel) { panel.hidden = panel.getAttribute('data-auth-panel') !== target; });
      });
    });
    const otpForm = qs('#otpForm');
    if (otpForm) {
      otpForm.addEventListener('submit', function (e) {
        e.preventDefault();
        const phoneEl = qs('#otpPhone');
        const err = qs('#otpPhoneError');
        const phone = toEn(phoneEl.value).replace(/\D/g, '');
        if (!/^09\d{9}$/.test(phone)) { if (err) err.textContent = 'شماره موبایل باید ۱۱ رقم و با ۰۹ شروع شود.'; phoneEl.focus(); return; }
        if (err) err.textContent = '';
        const step1 = qs('#otpStep1'), step2 = qs('#otpStep2');
        if (step1) step1.hidden = true;
        if (step2) step2.hidden = false;
        const shown = qs('#otpPhoneShown');
        if (shown) shown.textContent = toFa(phone);
        const codeEl = qs('#otpCode'); if (codeEl) { codeEl.value = ''; setTimeout(function () { codeEl.focus(); }, 60); }
        toast('کد تأیید نمایشی: ۱۲۳۴۵۶');
      });
    }
    const verifyForm = qs('#otpVerifyForm');
    if (verifyForm) {
      verifyForm.addEventListener('submit', function (e) {
        e.preventDefault();
        const codeEl = qs('#otpCode');
        const err = qs('#otpCodeError');
        const code = toEn(codeEl.value).replace(/\D/g, '');
        if (code !== '123456') { if (err) err.textContent = 'کد وارد شده درست نیست. برای این نسخه نمایشی کد ۱۲۳۴۵۶ را وارد کنید.'; codeEl.focus(); return; }
        if (err) err.textContent = '';
        const step2 = qs('#otpStep2'), done = qs('#otpDone');
        if (step2) step2.hidden = true;
        if (done) done.hidden = false;
        toast('ورود با موفقیت انجام شد.');
      });
    }
    const resend = qs('#otpResend');
    if (resend) resend.addEventListener('click', function () { toast('کد تأیید نمایشی: ۱۲۳۴۵۶'); });
    const passForm = qs('#passForm');
    if (passForm) passForm.addEventListener('submit', function (e) {
      e.preventDefault();
      const phone = toEn(qs('#passPhone').value).replace(/\D/g, '');
      const pass = qs('#passPassword').value;
      const err = qs('#passError');
      if (!/^09\d{9}$/.test(phone)) { if (err) err.textContent = 'شماره موبایل معتبر وارد کنید.'; return; }
      if (pass.length < 4) { if (err) err.textContent = 'رمز عبور باید حداقل ۴ کاراکتر باشد.'; return; }
      if (err) err.textContent = '';
      passForm.hidden = true;
      const done = qs('#passDone');
      if (done) done.hidden = false;
      toast('ورود نمایشی با موفقیت انجام شد.');
    });
  }

  /* ---------------- after sales serial lookup ---------------- */
  const SERIALS = {
    'NM-1403-0451': { product: 'کت‌وشلوار کلاسیک الوانو', customer: 'آرمان رضایی', bought: '۱۴۰۳/۰۵/۰۹', expiry: '۱۴۰۶/۰۵/۰۹', status: 'فعال', note: 'گارانتی دوخت و پارچه تا ۲۴ ماه از تاریخ خرید. تعمیر و اصلاح سایز در طول دوره گارانتی برای یک بار رایگان است.' },
    'NM-1404-1027': { product: 'پیراهن کتان تابستانی', customer: 'سارا محمدی', bought: '۱۴۰۴/۰۲/۱۸', expiry: '۱۴۰۵/۰۲/۱۸', status: 'فعال', note: 'گارانتی ۱۲ ماهه دوخت. خدمات رایگان: تعویض دکمه و رفع ایراد درز در طول دوره گارانتی.' },
    'NM-1402-0098': { product: 'پالتو جین کلاسیک', customer: 'امیر حسینی', bought: '۱۴۰۲/۰۹/۰۲', expiry: '۱۴۰۴/۰۹/۰۲', status: 'منقضی‌شده', note: 'دوره گارانتی به پایان رسیده است، اما خدمات تعمیر با هزینه جداگانه از طریق فروشگاه قابل انجام است.' }
  };
  function initSerial() {
    const form = qs('#serialForm');
    if (!form) return;
    const input = qs('#serialInput'), out = qs('#serialResult');
    function lookup() {
      const code = toEn(input.value).toUpperCase().replace(/[\s\u2010-\u2015_]+/g, '-').replace(/-+/g, '-').replace(/^-|-$/g, '');
      if (!code) { out.innerHTML = '<div class="form-error">لطفاً شناسه گارانتی را وارد کنید.</div>'; return; }
      const rec = SERIALS[code];
      if (!rec) {
        out.innerHTML = '<div class="form-error">شناسه «' + esc(code) + '» در سامانه خدمات پس از فروش نمد ثبت نشده است. شناسه را از کارت گارانتی بخوانید یا با پشتیبانی تماس بگیرید.</div>';
        return;
      }
      const active = rec.status === 'فعال';
      out.innerHTML = '<div class="warranty-result">' +
        '<div class="warranty-result__head"><h3>' + ICON.shield + ' ' + esc(rec.product) + '</h3><span class="status-chip' + (active ? '' : ' status-chip--gold') + '">' + esc(rec.status) + '</span></div>' +
        '<div class="info-grid">' +
          '<div class="info-tile"><span>شناسه گارانتی</span><strong style="direction:ltr;text-align:right">' + esc(code) + '</strong></div>' +
          '<div class="info-tile"><span>نام دارنده</span><strong>' + esc(rec.customer) + '</strong></div>' +
          '<div class="info-tile"><span>تاریخ خرید</span><strong>' + esc(rec.bought) + '</strong></div>' +
          '<div class="info-tile"><span>پایان دوره گارانتی</span><strong>' + esc(rec.expiry) + '</strong></div>' +
        '</div>' +
        '<p>' + esc(rec.note) + '</p>' +
        (active ? '<a class="btn btn--primary btn--sm" href="' + ROOT + 'consultation/index.html">ثبت درخواست تعمیر و مشاوره</a>' : '<a class="btn btn--outline btn--sm" href="' + ROOT + 'contact/index.html">تماس با پشتیبانی</a>') +
        '</div>';
    }
    form.addEventListener('submit', function (e) { e.preventDefault(); lookup(); });
    const pre = new URLSearchParams(location.search).get('serial');
    if (pre) { input.value = pre; lookup(); }
    qsa('[data-serial-chip]').forEach(function (chip) {
      chip.addEventListener('click', function () { input.value = chip.getAttribute('data-serial-chip'); lookup(); input.focus(); });
    });
  }

  /* ---------------- bulk purchase builder ---------------- */
  function initBulk() {
    const form = qs('#bulkForm');
    if (!form) return;
    const sel = qs('#bulkProduct'), qtyEl = qs('#bulkQty'), tbody = qs('#bulkTableBody'), emptyEl = qs('#bulkEmpty');
    const sumQty = qs('#bulkTotalQty'), sumRaw = qs('#bulkRawTotal'), sumDisc = qs('#bulkDiscount'), sumTotal = qs('#bulkTotal'), noteEl = qs('#bulkTierNote');
    const tiers = [ { min: 10, pct: 8, label: '۸٪ تخفیف برای ۱۰ عدد و بیشتر' }, { min: 25, pct: 12, label: '۱۲٪ تخفیف برای ۲۵ عدد و بیشتر' }, { min: 50, pct: 18, label: '۱۸٪ تخفیف برای ۵۰ عدد و بیشتر' } ];
    const eligible = PRODUCTS.filter(isInStock);
    sel.innerHTML = '<option value="">انتخاب محصول</option>' + eligible.map(function (p) {
      return '<option value="' + p.id + '">' + esc(p.name) + ' · ' + toman(p.price) + '</option>';
    }).join('');
    let items = store.get('namad_bulk', []);
    if (!Array.isArray(items)) items = [];
    items = items.filter(function (it) { return it && findP(it.id) && it.qty > 0; }).map(function (it) { return { id: String(it.id), qty: Math.max(1, parseInt(it.qty, 10) || 1) }; });
    function render() {
      store.set('namad_bulk', items);
      const totalQty = items.reduce(function (n, it) { return n + it.qty; }, 0);
      const raw = items.reduce(function (s, it) { const p = findP(it.id); return s + (p ? p.price * it.qty : 0); }, 0);
      let pct = 0; tiers.forEach(function (t) { if (totalQty >= t.min) pct = t.pct; });
      const disc = Math.round(raw * pct / 100 / 1000) * 1000;
      tbody.innerHTML = items.map(function (it) {
        const p = findP(it.id);
        return '<tr><td class="wrap-cell"><strong>' + esc(p.name) + '</strong></td><td>' + toman(p.price) + '</td><td>' + toFa(it.qty) + '</td><td><strong>' + toman(p.price * it.qty) + '</strong></td><td><button class="cart-line__remove" type="button" data-bulk-remove="' + it.id + '" aria-label="حذف ' + esc(p.name) + '">' + ICON.trash + '</button></td></tr>';
      }).join('');
      if (emptyEl) emptyEl.hidden = items.length > 0;
      const wrap = qs('#bulkTableWrap'); if (wrap) wrap.hidden = items.length === 0;
      sumQty.textContent = toFa(totalQty) + ' عدد';
      sumRaw.textContent = toman(raw);
      sumDisc.textContent = pct ? '− ' + toman(disc) : 'بدون تخفیف';
      sumTotal.textContent = toman(Math.max(0, raw - disc));
      if (noteEl) noteEl.textContent = pct ? 'تخفیف پلکانی ' + toFa(pct) + ' درصدی اعمال شد.' : (totalQty ? 'با رسیدن به ۱۰ عدد، تخفیف پلکانی فعال می‌شود.' : 'سبد عمده هنوز خالی است.');
      qsa('[data-tier-min]').forEach(function (el) { el.classList.toggle('is-active', totalQty >= parseInt(el.getAttribute('data-tier-min'), 10)); });
    }
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      const id = sel.value;
      const qty = Math.max(1, Math.min(500, parseInt(toEn(qtyEl.value).replace(/\D/g, ''), 10) || 0));
      if (!id) { toast('ابتدا یک محصول انتخاب کنید.'); sel.focus(); return; }
      if (!qty) { toast('تعداد را درست وارد کنید.'); qtyEl.focus(); return; }
      const existing = items.find(function (it) { return it.id === String(id); });
      if (existing) existing.qty += qty; else items.push({ id: String(id), qty: qty });
      qtyEl.value = '';
      render();
      toast('به سبد خرید عمده اضافه شد.');
    });
    tbody.addEventListener('click', function (e) {
      const btn = e.target.closest('[data-bulk-remove]');
      if (!btn) return;
      items = items.filter(function (it) { return it.id !== btn.getAttribute('data-bulk-remove'); });
      render();
    });
    const reqForm = qs('#bulkRequestForm');
    if (reqForm) reqForm.addEventListener('submit', function (e) {
      if (!items.length) {
        e.preventDefault(); e.stopImmediatePropagation();
        toast('برای ثبت درخواست، حداقل یک محصول به سبد عمده اضافه کنید.');
        return;
      }
      const hidden = qs('#bulkSummaryField');
      if (hidden) {
        hidden.value = items.map(function (it) { const p = findP(it.id); return p.name + ' × ' + it.qty; }).join('، ');
      }
    });
    render();
  }

  /* ---------------- generic forms ---------------- */
  function initForms() {
    qsa('[data-demo-form]').forEach(function (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        if (!form.checkValidity()) { form.reportValidity(); return; }
        const scope = form.closest('[data-form-scope]') || form.parentNode;
        const success = scope.querySelector('[data-form-success]');
        if (success) {
          success.hidden = false;
          if (form.hasAttribute('data-hide-on-success')) form.hidden = true;
          success.setAttribute('tabindex', '-1');
          success.focus({ preventScroll: true });
          if (success.scrollIntoView) success.scrollIntoView({ behavior: REDUCED ? 'auto' : 'smooth', block: 'center' });
        }
        const msg = form.getAttribute('data-success-toast');
        if (msg) toast(msg);
        if (!form.hasAttribute('data-keep-values')) form.reset();
        qsa('.dropzone__file', form).forEach(function (f) { f.textContent = ''; f.hidden = true; });
      });
    });
    // file uploads
    qsa('.dropzone input[type="file"]').forEach(function (input) {
      input.addEventListener('change', function () {
        const dz = input.closest('.dropzone');
        const out = dz ? dz.querySelector('.dropzone__file') : null;
        if (out) {
          if (input.files && input.files.length) {
            const names = Array.prototype.slice.call(input.files, 0, 3).map(function (f) { return f.name; }).join('، ');
            out.textContent = 'فایل انتخاب‌شده: ' + names;
            out.hidden = false;
          } else { out.textContent = ''; out.hidden = true; }
        }
      });
    });
    const news = qs('#newsletterForm');
    if (news) news.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!news.checkValidity()) { news.reportValidity(); return; }
      const scope = news.closest('[data-form-scope]') || news.parentNode;
      const success = scope.querySelector('[data-form-success]');
      news.hidden = true;
      if (success) success.hidden = false;
      news.reset();
      toast('عضویت شما در خبرنامه ثبت شد.');
    });
    const logout = qs('[data-logout]');
    if (logout) logout.addEventListener('click', function (e) {
      e.preventDefault();
      toast('از حساب نمایشی خارج شدید. در حال انتقال به صفحه ورود...');
      setTimeout(function () { location.href = ROOT + 'loginRegister/index.html'; }, 700);
    });
  }

  /* ---------------- blog filter ---------------- */
  function initBlogFilter() {
    const buttons = qsa('[data-blog-filter]');
    if (!buttons.length) return;
    buttons.forEach(function (btn) {
      btn.addEventListener('click', function () {
        const cat = btn.getAttribute('data-blog-filter');
        buttons.forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
        qsa('[data-blog-cat]').forEach(function (el) { el.hidden = !(cat === 'all' || el.getAttribute('data-blog-cat') === cat); });
      });
    });
  }

  /* ---------------- checkout submit ---------------- */
  function initCheckout() {
    const form = qs('#checkoutForm');
    if (!form) return;
    qsa('input[name="shipping"]').forEach(function (r) { r.addEventListener('change', renderCheckoutSummary); });
    const applyBtn = qs('[data-apply-coupon]');
    if (applyBtn) applyBtn.addEventListener('click', applyCoupon);
    const couponInput = qs('#couponInput');
    if (couponInput) couponInput.addEventListener('keydown', function (e) { if (e.key === 'Enter') { e.preventDefault(); applyCoupon(); } });
    const removeBtn = qs('[data-remove-coupon]');
    if (removeBtn) removeBtn.addEventListener('click', removeCoupon);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!cart.length) { toast('سبد خرید خالی است.'); return; }
      if (!form.checkValidity()) { form.reportValidity(); const bad = form.querySelector(':invalid'); if (bad) bad.focus(); return; }
      const method = selectedShipping();
      const totals = calcTotals(method, true);
      const name = (qs('#ckName') || {}).value || 'مشتری نمد';
      const city = (qs('#ckCity') || {}).value || '';
      const addr = (qs('#ckAddress') || {}).value || '';
      const payEl = qs('input[name="payment"]:checked');
      const payLabel = payEl ? payEl.getAttribute('data-label') : 'درگاه اینترنتی';
      const shipLabels = { post: 'پست پیشتاز', courier: 'پیک تهران', pickup: 'تحویل حضوری' };
      const code = 'NM-' + toFa(String(Date.now()).slice(-6));
      orderPlaced = true;
      const ok = qs('#orderSuccess');
      const area = qs('#checkoutArea');
      if (ok) {
        const codeEl = qs('[data-order-code]', ok);
        if (codeEl) codeEl.textContent = code;
        const detail = qs('[data-order-detail]', ok);
        if (detail) detail.innerHTML = 'سفارش <strong>' + esc(name) + '</strong> با روش <strong>' + esc(shipLabels[method] || method) + '</strong> و پرداخت <strong>' + esc(payLabel) + '</strong> ثبت شد. مبلغ قابل پرداخت: <strong>' + toman(totals.total) + '</strong>' +
          (city || addr ? '<br>نشانی: ' + esc(city) + '، ' + esc(addr) : '');
        if (area) area.hidden = true;
        ok.hidden = false;
        ok.setAttribute('tabindex', '-1');
        ok.focus({ preventScroll: true });
        ok.scrollIntoView({ behavior: REDUCED ? 'auto' : 'smooth', block: 'start' });
      }
      cart = [];
      coupon = null;
      saveCart();
      saveCoupon();
      renderCheckout();
      syncUI();
    });
  }

  /* ---------------- delegated events ---------------- */
  document.addEventListener('click', function (e) {
    let t = e.target;

    const openSearchBtn = t.closest('[data-open-search]');
    if (openSearchBtn) { e.preventDefault(); openSearch(); return; }

    const openCartBtn = t.closest('[data-open-cart]');
    if (openCartBtn) { e.preventDefault(); openLayer(qs('#cartDrawer'), {}); return; }

    const openWishBtn = t.closest('[data-open-wishlist]');
    if (openWishBtn) { e.preventDefault(); openLayer(qs('#wishlistDrawer'), {}); return; }

    const openMenuBtn = t.closest('[data-open-menu]');
    if (openMenuBtn) { e.preventDefault(); openLayer(qs('#mobileNav'), {}); return; }

    const closeBtn = t.closest('[data-close-layer]');
    if (closeBtn) {
      const layerEl = closeBtn.closest('.drawer, .modal, .lightbox, .search-overlay');
      if (layerEl) closeLayer(layerEl);
      return;
    }

    const wishBtn = t.closest('[data-wishlist]');
    if (wishBtn) { e.preventDefault(); toggleWish(wishBtn.getAttribute('data-wishlist')); return; }

    const cmpBtn = t.closest('[data-compare]');
    if (cmpBtn) { e.preventDefault(); toggleCompare(cmpBtn.getAttribute('data-compare')); return; }

    const qvBtn = t.closest('[data-quick-view]');
    if (qvBtn) { e.preventDefault(); openQuick(qvBtn.getAttribute('data-quick-view')); return; }

    const addBtn = t.closest('[data-add-to-cart]');
    if (addBtn) {
      if (addBtn.disabled) return;
      e.preventDefault();
      addToCart(addBtn.getAttribute('data-add-to-cart'), 1);
      return;
    }

    const incBtn = t.closest('[data-cart-inc]');
    if (incBtn) { changeQty(incBtn.getAttribute('data-cart-inc'), 1); return; }
    const decBtn = t.closest('[data-cart-dec]');
    if (decBtn) { changeQty(decBtn.getAttribute('data-cart-dec'), -1); return; }
    const remBtn = t.closest('[data-cart-remove]');
    if (remBtn) { removeFromCart(remBtn.getAttribute('data-cart-remove')); return; }

    // quick view internal controls
    const qvSize = t.closest('[data-qv-size]');
    if (qvSize) {
      const modal = qvSize.closest('#quickView');
      if (modal) {
        modal.setAttribute('data-size', qvSize.getAttribute('data-qv-size'));
        qsa('[data-qv-size]', modal).forEach(function (b) { b.setAttribute('aria-pressed', b === qvSize ? 'true' : 'false'); });
        const lbl = modal.querySelector('[data-qv-size-label]'); if (lbl) lbl.textContent = qvSize.getAttribute('data-qv-size');
      }
      return;
    }
    const qvColor = t.closest('[data-qv-color]');
    if (qvColor) {
      const modal = qvColor.closest('#quickView');
      if (modal) {
        modal.setAttribute('data-color', qvColor.getAttribute('data-qv-color'));
        qsa('[data-qv-color]', modal).forEach(function (b) { b.setAttribute('aria-pressed', b === qvColor ? 'true' : 'false'); });
        const lbl = modal.querySelector('[data-qv-color-label]'); if (lbl) lbl.textContent = qvColor.getAttribute('data-qv-color');
      }
      return;
    }
    const qvInc = t.closest('[data-qv-inc]');
    const qvDec = t.closest('[data-qv-dec]');
    if (qvInc || qvDec) {
      const modal = (qvInc || qvDec).closest('#quickView');
      if (modal) {
        const p = findP(modal.getAttribute('data-id'));
        const max = Math.max(1, Math.min(10, (p && p.stock) || 10));
        let q = parseInt(modal.getAttribute('data-qty') || '1', 10);
        q = Math.max(1, Math.min(max, q + (qvInc ? 1 : -1)));
        modal.setAttribute('data-qty', String(q));
        const out = modal.querySelector('[data-qv-qty]'); if (out) out.textContent = toFa(q);
      }
      return;
    }
    const qvAdd = t.closest('[data-qv-add]');
    if (qvAdd) {
      if (qvAdd.disabled) return;
      const modal = qvAdd.closest('#quickView');
      const p = findP(modal.getAttribute('data-id'));
      if (p) {
        const ok = addToCart(p.id, parseInt(modal.getAttribute('data-qty') || '1', 10), modal.getAttribute('data-size'), modal.getAttribute('data-color'));
        if (ok) closeLayer(modal);
      }
      return;
    }

    // shop chips
    const chip = t.closest('[data-chip-type]');
    if (chip) {
      const type = chip.getAttribute('data-chip-type'), val = chip.getAttribute('data-chip-value');
      if (type === 'cat') { const i = qs('input[name="cat"][value="' + CSS.escape(val) + '"]'); if (i) i.checked = false; }
      else if (type === 'color') { const i = qs('input[name="color"][value="' + CSS.escape(val) + '"]'); if (i) i.checked = false; }
      else if (type === 'size') { const i = qs('input[name="size"][value="' + CSS.escape(val) + '"]'); if (i) i.checked = false; }
      else if (type === 'stock') { const i = qs('#onlyStock'); if (i) i.checked = false; }
      else if (type === 'sale') { shopState.saleOnly = false; }
      else if (type === 'min') { const i = qs('#priceMin'); if (i) i.value = ''; }
      else if (type === 'max') { const i = qs('#priceMax'); if (i) i.value = ''; }
      else if (type === 'q') { const i = qs('#shopSearch'); if (i) i.value = ''; }
      shopState.limit = 12;
      readShopControls();
      renderShop();
      return;
    }
    const clearBtn = t.closest('[data-clear-filters]');
    if (clearBtn) { clearShopFilters(false); return; }

    const clearCompare = t.closest('[data-compare-clear]');
    if (clearCompare) { compareList = []; saveCompare(); syncUI(); toast('فهرست مقایسه پاک شد.'); return; }

    const demoToast = t.closest('[data-demo-toast]');
    if (demoToast) { e.preventDefault(); toast(demoToast.getAttribute('data-demo-toast') || 'این بخش در نسخه نمایشی فعال است.'); return; }

    const lbItem = t.closest('[data-lightbox]');
    if (lbItem) { e.preventDefault(); openLightbox(lbItem); return; }

  });

  /* ---------------- boot ---------------- */
  function syncUI() {
    updateCounts();
    updateWishButtons();
    updateCompareButtons();
    renderCartDrawer();
    renderWishlistDrawer();
    renderLikedPage();
    renderCartPage();
    renderCheckout();
    renderComparePage();
  }

  function boot() {
    initHeader();
    initHero();
    initSearch();
    initShop();
    initProductPage();
    initGallery();
    initCountdown();
    initAuth();
    initSerial();
    initBulk();
    initForms();
    initBlogFilter();
    initCheckout();
    syncUI();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();
})();
