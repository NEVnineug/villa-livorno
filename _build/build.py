#!/usr/bin/env python3
"""Static site generator for Villa LIVORNO.

Run:  python3 _build/build.py
Writes the *.html pages, sitemap.xml and robots.txt to the repository root.

Content lives in _build/content.py, shared markup (header, footer, forms,
icons) lives here. Photos: drop files listed in assets/photos/README.md into
assets/photos/ and rebuild — every image slot then shows the real photo
instead of the illustrated scene.
"""
import html
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as C  # noqa: E402

PHOTO_DIR = os.path.join(ROOT, "assets", "photos")
ASSET_VER = "5"


def esc(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------- icons
ICONS = {
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "phone": '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "pin": '<path d="M12 21s-7-6.1-7-11.5A7 7 0 0 1 19 9.5C19 14.9 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    "area": '<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>',
    "guests": '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 5.2a3 3 0 0 1 0 5.6M18 14.4c1.8.9 3 2.9 3 5.6"/>',
    "mountain": '<path d="m2 20 7-12 4 6 3-4 6 10z"/><path d="m7.5 10.5 1.5 1.5 1.5-1.5"/>',
    "wave": '<path d="M2 16c2 0 2-1.5 4-1.5S8 16 10 16s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5M2 20c2 0 2-1.5 4-1.5S8 20 10 20s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><path d="M8 12V5a2 2 0 0 1 4 0M16 12V5a2 2 0 0 0-4 0M8 8h8"/>',
    "flame": '<path d="M12 21c-3.9 0-7-2.7-7-6.5 0-3.4 2.5-5.4 3.5-8 1.6 1.4 2.5 3 2.5 4.5 1-1 1.8-2.6 2-4.5 2.5 2 6 5 6 8.5 0 3.5-3.1 6-7 6z"/>',
    "tub": '<path d="M3 11h18v3a6 6 0 0 1-6 6H9a6 6 0 0 1-6-6z"/><path d="M8 8c0-1.5 1.5-1.5 1.5-3M12 8c0-1.5 1.5-1.5 1.5-3M16 8c0-1.5 1.5-1.5 1.5-3"/>',
    "dish": '<path d="M3 17h18M5 17a7 7 0 0 1 14 0M12 8V6M10 6h4"/><path d="M4 20h16"/>',
    "parking": '<rect x="3" y="3" width="18" height="18" rx="3"/><path d="M9 17V7h4a3 3 0 0 1 0 6H9"/>',
    "ski": '<circle cx="15" cy="4.5" r="1.8"/><path d="m4 21 17-7M7 12l4-3 3 3-3 4M11 9l2-2"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "thermo": '<path d="M14 14.5V5a2 2 0 0 0-4 0v9.5a4 4 0 1 0 4 0z"/><path d="M12 9v7"/>',
    "check": '<path d="m4 12.5 5 5L20 6.5"/>',
    "chev-l": '<path d="m15 5-7 7 7 7"/>',
    "chev-r": '<path d="m9 5 7 7-7 7"/>',
    "close": '<path d="M6 6l12 12M18 6 6 18"/>',
    "calendar": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "glass": '<path d="M7 3h10l-1 7a4 4 0 0 1-8 0zM12 14v7M8 21h8"/>',
    "star": '<path d="m12 3 2.7 5.6 6.1.9-4.4 4.3 1 6.1L12 17l-5.4 2.9 1-6.1L3.2 9.5l6.1-.9z"/>',
    "drying": '<path d="M6 3v18M18 3v18M6 7h12M6 12h12"/><path d="M9 12v6M15 12v6"/>',
    "route": '<circle cx="6" cy="19" r="2"/><circle cx="18" cy="5" r="2"/><path d="M8 19h7a3.5 3.5 0 0 0 0-7H9a3.5 3.5 0 0 1 0-7h7"/>',
    "instagram": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>',
    "kids": '<circle cx="12" cy="6" r="2.5"/><path d="M7 21v-5l-2-4 4-2h6l4 2-2 4v5M9 21v-4h6v4"/>',
    "ring": '<circle cx="12" cy="15" r="6"/><path d="m9 4 3 4 3-4-1.5-1.5h-3z"/>',
    "external": '<path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/>',
}
FILLED = {
    "telegram": '<path fill="currentColor" stroke="none" d="M21.9 4.3 18.6 19.8c-.2 1.1-.9 1.4-1.8.9l-5-3.7-2.4 2.3c-.3.3-.5.5-1 .5l.4-5.1 9.2-8.3c.4-.4-.1-.6-.6-.2L6 13.4l-4.9-1.5c-1.1-.3-1.1-1.1.2-1.6L20.5 2.9c.9-.3 1.7.2 1.4 1.4z"/>',
    "viber": '<path fill="currentColor" stroke="none" d="M11.4 2c-2.9 0-6.6.4-8.1 4-.8 2-1 4.8-.9 7.4.1 2.2.5 4.4 2.4 5.9v2.9c0 .5.6.8 1 .4l2.3-2.5c1.3.2 2.7.2 4 .2 3 0 6.7-.4 8.1-4 .9-2.2 1-5.4.6-8.2C20 3.3 15.8 2 11.4 2zm5.3 13.6c-.4.6-1.1 1.4-1.9 1.4-1.2 0-4-1.4-6-3.6-2-2.1-3.2-4.8-3.1-5.8.1-.8.8-1.4 1.5-1.8.3-.2.7-.1.9.2l1.3 1.9c.2.3.1.7-.1.9l-.7.6c.3 1.3 2.1 3.2 3.6 3.6l.6-.7c.2-.3.6-.3.9-.1l1.9 1.3c.3.2.4.7.2 1zM12 5.3c2.9.1 5.1 2.3 5.2 5.2 0 .3-.2.5-.5.5s-.5-.2-.5-.5c-.1-2.4-1.8-4.1-4.2-4.2-.3 0-.5-.2-.5-.5s.2-.5.5-.5zm0 1.9c1.8.1 3.1 1.4 3.2 3.2 0 .3-.2.5-.5.5s-.5-.2-.5-.5c-.1-1.2-1-2.1-2.2-2.2-.3 0-.5-.2-.5-.5s.2-.5.5-.5zm0 1.9c.7 0 1.3.6 1.3 1.3 0 .3-.2.5-.5.5s-.5-.2-.5-.5c0-.2-.1-.3-.3-.3-.3 0-.5-.2-.5-.5s.2-.5.5-.5z"/>',
    "whatsapp": '<path fill="currentColor" stroke="none" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.6 0-3.1-.4-4.4-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.7-.3-1.5-.7-2.3-1.5-.6-.6-1-1.2-1.2-1.6-.1-.2 0-.4.1-.5l.4-.5.3-.4v-.4l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.3-.3-.4-.6-.5z"/>',
}


def icon(name, cls=""):
    c = f' class="{cls}"' if cls else ""
    if name in FILLED:
        return f'<svg{c} viewBox="0 0 24 24" aria-hidden="true" focusable="false">{FILLED[name]}</svg>'
    return (f'<svg{c} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{ICONS[name]}</svg>')


ARROW = icon("arrow", "arrow")


# ---------------------------------------------------------------- media
def has_photo(photo):
    return bool(photo) and os.path.exists(os.path.join(PHOTO_DIR, photo + ".jpg"))


def photo_url(photo, small=False):
    return f"assets/photos/{photo}{'-sm' if small else ''}.jpg"


def media(scene, photo, alt, tag=None, cls="", seed=1, eager=False, style="", sizes="100vw"):
    """An image slot: real photo (assets/photos/<photo>.jpg + -sm.jpg) or an illustrated fallback scene."""
    attrs = f'class="{("media " + cls).strip()}" data-scene="{scene}" data-seed="{seed}"'
    if style:
        attrs += f' style="{style}"'
    tag_html = f'<span class="media__tag">{esc(tag)}</span>' if tag else ""
    if has_photo(photo):
        loading = 'fetchpriority="high"' if eager else 'loading="lazy"'
        img = (f'<img src="{photo_url(photo)}" srcset="{photo_url(photo, True)} 800w, {photo_url(photo)} 1600w" '
               f'sizes="{sizes}" alt="{esc(alt)}" {loading} decoding="async">')
        attrs = attrs.replace(f' data-scene="{scene}" data-seed="{seed}"', "")
        return f'<div {attrs}>{img}{tag_html}</div>'
    if not alt:
        return f'<div {attrs} aria-hidden="true">{tag_html}</div>'
    return f'<div {attrs} role="img" aria-label="{esc(alt)}">{tag_html}</div>'


# ---------------------------------------------------------------- partials
NAV = [
    ("rooms.html", "Номери"),
    ("leisure.html", "Послуги"),
    ("leisure.html#restaurant", "Ресторан"),
    ("gallery.html", "Галерея"),
    ("contacts.html", "Контакти"),
]

LOGO = ('<a class="logo" href="index.html" aria-label="Villa LIVORNO — на головну">'
        '<img class="logo__mark" src="assets/img/logo-gold.png" alt="" width="48" height="48">'
        '<span class="logo__text"><span class="logo__villa">Villa</span><span class="logo__name">LIVORNO</span></span></a>')


def header(active, solid=False):
    items = []
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    mob = []
    for i, (href, label) in enumerate(NAV + [("booking.html", "Бронювання")], 1):
        cur = ' aria-current="page"' if href == active else ""
        mob.append(f'<li><a href="{href}"{cur}>{label}<small>0{i}</small></a></li>')
    return f'''
<a class="skip-link" href="#main">Перейти до змісту</a>
<header class="site-header{' site-header--solid' if solid else ''}">
  <div class="container header-inner">
    {LOGO}
    <nav class="nav" aria-label="Головне меню"><ul>{"".join(items)}</ul></nav>
    <a class="header-phone" href="tel:{C.PHONE_BOOK_TEL}"><small>Бронювання</small>{C.PHONE_BOOK}</a>
    <a class="btn btn--sm header-cta" href="booking.html">Забронювати</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="mobile-menu" aria-label="Відкрити меню"><span></span></button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu" aria-hidden="true">
  <nav aria-label="Мобільне меню"><ul>{"".join(mob)}</ul></nav>
  <div class="mobile-menu__contacts">
    <small style="opacity:.6;letter-spacing:.12em;text-transform:uppercase;font-size:.72rem;font-weight:700">Відділ бронювання</small>
    <a class="tel" href="tel:{C.PHONE_BOOK_TEL}">{C.PHONE_BOOK}</a>
    <div class="messengers">{messengers(dark=True, tel=False)}</div>
    <a class="btn btn--block" href="booking.html">Перевірити дати {ARROW}</a>
  </div>
</div>'''


def messengers(dark=False, tel=True, mail=False, insta=False):
    out = []
    if tel:
        out.append(f'<a class="msg-btn msg-btn--tel" href="tel:{C.PHONE_BOOK_TEL}">{icon("phone")}Подзвонити</a>')
    out.append(f'<a class="msg-btn msg-btn--viber" href="viber://chat?number=%2B{C.PHONE_BOOK_TEL.lstrip("+")}">{icon("viber")}Viber</a>')
    out.append(f'<a class="msg-btn msg-btn--tg" href="{C.TELEGRAM}" target="_blank" rel="noopener">{icon("telegram")}Telegram</a>')
    if insta:
        out.append(f'<a class="msg-btn msg-btn--ig" href="{C.INSTAGRAM}" target="_blank" rel="noopener">{icon("instagram")}Instagram</a>')
    if mail:
        out.append(f'<a class="msg-btn msg-btn--mail" href="mailto:{C.EMAIL}">{icon("mail")}E-mail</a>')
    return "".join(out)


def footer():
    return f'''
<footer class="site-footer">
  <div class="container">
    <div class="footer-top">
      <div>
        {LOGO}
        <p style="max-width:34ch;margin-top:1.25rem">Куточок Італії в серці Карпат — за 1,7 км від курорту «Буковель». 33 номери, відкритий басейн з теплою водою, баня на дровах, чан і ресторан.</p>
        <p style="margin-top:1rem;font-family:var(--font-display);font-style:italic;font-size:1.2rem;color:var(--gold-300)">«Позбавимо втоми — відновимо сили!»</p>
      </div>
      <div>
        <h3>Сайт</h3>
        <ul>
          <li><a href="rooms.html">Номери</a></li>
          <li><a href="leisure.html">Басейн, баня і чан</a></li>
          <li><a href="leisure.html#events">Весілля та свята</a></li>
          <li><a href="leisure.html#restaurant">Ресторан</a></li>
          <li><a href="gallery.html">Галерея</a></li>
          <li><a href="booking.html">Бронювання</a></li>
          <li><a href="contacts.html">Контакти</a></li>
        </ul>
      </div>
      <div>
        <h3>Зв'язок</h3>
        <ul>
          <li><small style="opacity:.6">Відділ бронювання</small><br><a class="big-tel" href="tel:{C.PHONE_BOOK_TEL}">{C.PHONE_BOOK}</a></li>
          <li><small style="opacity:.6">Рецепція</small><br><a href="tel:{C.PHONE_MSG_TEL}">{C.PHONE_MSG}</a></li>
          <li><a href="mailto:{C.EMAIL}">{C.EMAIL}</a></li>
        </ul>
      </div>
      <div>
        <h3>Адреса</h3>
        <address style="font-style:normal">{C.ADDRESS_HTML}</address>
        <p class="mt-2"><a href="{C.MAPS_LINK}" target="_blank" rel="noopener">Прокласти маршрут ↗</a></p>
        <div class="messengers mt-3">{messengers(dark=True, tel=False, insta=True)}</div>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Villa LIVORNO, Поляниця · Буковель</span>
      <a href="booking.html#rules">Правила бронювання і поселення</a>
    </div>
  </div>
</footer>
<nav class="action-bar" aria-label="Швидкі дії">
  <a href="tel:{C.PHONE_BOOK_TEL}">{icon("phone")}Дзвінок</a>
  <a href="viber://chat?number=%2B{C.PHONE_BOOK_TEL.lstrip("+")}">{icon("viber")}Viber</a>
  <a class="primary" href="booking.html">Забронювати</a>
</nav>'''


def room_options(selected=""):
    opts = ['<option value="">Будь-який номер</option>']
    for r in C.ROOMS:
        sel = " selected" if r["name"] == selected else ""
        opts.append(f'<option value="{esc(r["name"])}"{sel}>{esc(r["name"])} · {r["area"]} м²</option>')
    return "".join(opts)


def guests_options(name="guests", default="2"):
    out = []
    for g in ["1", "2", "3", "4", "5", "6", "7+"]:
        sel = " selected" if g == default else ""
        out.append(f'<option value="{g}"{sel}>{g}</option>')
    return "".join(out)


def lead_form(fid="lead", title="Перевірити наявність", sub=None, topic="", with_dates=True, cta="Надіслати заявку"):
    sub = sub or "Залиште контакти і дати — менеджер перевірить наявність номерів та назве вартість. Ні до чого не зобов'язує."
    dates = ""
    if with_dates:
        dates = f'''
        <div class="field"><label for="{fid}-in">Заїзд</label><input id="{fid}-in" name="checkin" type="date" data-validate></div>
        <div class="field"><label for="{fid}-out">Виїзд</label><input id="{fid}-out" name="checkout" type="date" data-validate><span class="error" aria-live="polite"></span></div>
        <div class="field"><label for="{fid}-g">Гостей</label><select id="{fid}-g" name="guests">{guests_options()}</select></div>
        <div class="field"><label for="{fid}-r">Номер</label><select id="{fid}-r" name="room">{room_options()}</select></div>'''
    topic_input = f'<input type="hidden" name="topic" value="{esc(topic)}">' if topic else ""
    return f'''
<div class="form-card" id="{fid}">
  <h3>{title}</h3>
  <p>{sub}</p>
  <form class="lead-form" data-form="{fid}" novalidate>
    {topic_input}
    <div class="form-grid">
      <div class="field"><label for="{fid}-name">Ім'я *</label><input id="{fid}-name" name="name" type="text" autocomplete="name" required data-validate placeholder="Як до вас звертатися"><span class="error" aria-live="polite"></span></div>
      <div class="field"><label for="{fid}-phone">Телефон *</label><input id="{fid}-phone" name="phone" type="tel" inputmode="tel" autocomplete="tel" required data-validate placeholder="+380"><span class="error" aria-live="polite"></span></div>
      {dates}
      <div class="field full">
        <fieldset><legend>Як з вами зв'язатися</legend>
          <div class="seg" style="margin-top:.4rem">
            <label><input type="radio" name="contact" value="Дзвінок" checked><span>Дзвінок</span></label>
            <label><input type="radio" name="contact" value="Viber"><span>Viber</span></label>
            <label><input type="radio" name="contact" value="Telegram"><span>Telegram</span></label>
          </div>
        </fieldset>
      </div>
      <div class="field full"><label for="{fid}-c">Побажання</label><textarea id="{fid}-c" name="comment" rows="3" placeholder="Діти та їхній вік, ранній заїзд, святкова подія…"></textarea></div>
      <div class="hp" aria-hidden="true"><label>Не заповнюйте<input name="website" tabindex="-1" autocomplete="off"></label></div>
    </div>
    <div class="form-foot">
      <button class="btn btn--block" type="submit">{cta} {ARROW}</button>
      <p class="form-note">Або одразу: <a href="tel:{C.PHONE_BOOK_TEL}">{C.PHONE_BOOK}</a> · <a href="{C.TELEGRAM}" target="_blank" rel="noopener">Telegram</a> · Viber</p>
    </div>
  </form>
  <div class="form-success" role="status" aria-live="polite">
    <div class="check">{icon("check")}</div>
    <h3 data-sent-title>Залишився один крок</h3>
    <p data-sent-text>Ваша заявка готова. Надішліть її нам у зручний месенджер або на e-mail, чи просто зателефонуйте у відділ бронювання.</p>
    <p class="form-note" data-copied hidden>✓ Текст заявки скопійовано — вставте його в чат.</p>
    <div class="messengers">
      <a class="msg-btn msg-btn--tg" data-send="tg" href="{C.TELEGRAM}" target="_blank" rel="noopener">{icon("telegram")}Telegram</a>
      <a class="msg-btn msg-btn--viber" data-send="viber" href="viber://chat?number=%2B{C.PHONE_BOOK_TEL.lstrip("+")}">{icon("viber")}Viber</a>
      <a class="msg-btn msg-btn--mail" data-send="mail" href="mailto:{C.EMAIL}">{icon("mail")}E-mail</a>
      <a class="msg-btn msg-btn--tel" href="tel:{C.PHONE_BOOK_TEL}">{icon("phone")}Подзвонити</a>
    </div>
    <div class="summary"></div>
    <div class="row-between" style="align-items:center">
      <button class="link-arrow" type="button" data-copy style="background:none;border-left:0;border-right:0;border-top:0;cursor:pointer">Скопіювати текст заявки</button>
      <button class="link-arrow" type="button" data-again style="background:none;border-left:0;border-right:0;border-top:0;cursor:pointer">Змінити заявку</button>
    </div>
  </div>
</div>'''


def quickbook(action="booking.html"):
    return f'''
<form class="quickbook" action="{action}" method="get" aria-label="Швидкий пошук дат">
  <div class="qb-field"><label for="qb-in">Заїзд</label><input id="qb-in" name="checkin" type="date"></div>
  <div class="qb-field"><label for="qb-out">Виїзд</label><input id="qb-out" name="checkout" type="date"></div>
  <div class="qb-field"><label for="qb-g">Гостей</label><select id="qb-g" name="guests">{guests_options()}</select></div>
  <div class="qb-field"><label for="qb-r">Номер</label><select id="qb-r" name="room">{room_options()}</select></div>
  <div class="qb-submit"><button class="btn" type="submit">Перевірити наявність {ARROW}</button></div>
</form>'''


def page_hero(title, lead, crumbs, scene="dusk", photo=None, seed=4, eyebrow=None):
    bc = ['<li><a href="index.html">Головна</a></li>'] + [f'<li aria-current="page">{esc(c)}</li>' for c in crumbs]
    eb = f'<p class="hero__kicker">{eyebrow}</p>' if eyebrow else ""
    return f'''
<section class="page-hero">
  {media(scene, photo, title, seed=seed, eager=True)}
  <div class="container page-hero__inner">
    <nav aria-label="Хлібні крихти"><ol class="breadcrumbs">{"".join(bc)}</ol></nav>
    {eb}
    <h1>{title}</h1>
    <p>{lead}</p>
  </div>
</section>'''


def cta_band(title="Оберіть дати — ми підберемо номер", text=None, photo="villa-night"):
    text = text or "Надішліть заявку або зателефонуйте у відділ бронювання — перевіримо наявність і вартість на ваші дати."
    return f'''
<section class="cta-band">
  {media("forest", photo, "", seed=31)}
  <div class="container cta-band__inner">
    <div class="reveal"><h2>{title}</h2><p>{text}</p></div>
    <div class="cta-band__actions reveal" style="--d:.1s">
      <a class="btn" href="booking.html">Забронювати {ARROW}</a>
      <a class="btn btn--light" href="tel:{C.PHONE_BOOK_TEL}">{icon("phone")} {C.PHONE_BOOK}</a>
    </div>
  </div>
</section>'''


def faq(items):
    out = ['<div class="faq">']
    for q, a in items:
        out.append(f'<details><summary>{q}<span class="pm" aria-hidden="true"></span></summary><div class="answer"><p>{a}</p></div></details>')
    out.append("</div>")
    return "".join(out)


LIGHTBOX = f'''<dialog class="lightbox" aria-label="Перегляд фото">
  <div class="lightbox__inner">
    <div class="lightbox__stage"></div>
    <span class="lb-count" aria-live="polite"></span>
    <button class="lb-close" type="button" aria-label="Закрити">{icon("close")}</button>
    <button class="lb-prev" type="button" aria-label="Попереднє фото">{icon("chev-l")}</button>
    <button class="lb-next" type="button" aria-label="Наступне фото">{icon("chev-r")}</button>
    <p class="lb-caption"></p>
  </div>
</dialog>'''


# ---------------------------------------------------------------- layout
def layout(slug, title, desc, body, active="", solid_header=False, jsonld=None, extra_head=""):
    url = C.SITE_URL + ("" if slug == "index" else f"{slug}.html")
    ld = ""
    for block in (jsonld or []):
        ld += '<script type="application/ld+json">' + json.dumps(block, ensure_ascii=False) + "</script>\n"
    return f'''<!DOCTYPE html>
<html lang="uk" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#142620">
<meta property="og:type" content="website">
<meta property="og:locale" content="uk_UA">
<meta property="og:site_name" content="Villa LIVORNO">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{C.SITE_URL}assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/img/favicon-48.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="assets/css/style.css?v={ASSET_VER}">
{extra_head}{ld}</head>
<body>
{header(active, solid_header)}
<main id="main">
{body}
</main>
{footer()}
{LIGHTBOX}
<script src="assets/js/config.js?v={ASSET_VER}"></script>
<script src="assets/js/main.js?v={ASSET_VER}" defer></script>
</body>
</html>
'''


# expose helpers to content module
H = dict(has_photo=has_photo, photo_url=photo_url, media=media, icon=icon, ARROW=ARROW, lead_form=lead_form, quickbook=quickbook, page_hero=page_hero,
         cta_band=cta_band, faq=faq, messengers=messengers, esc=esc, room_options=room_options)


def main():
    pages = C.pages(H)
    written = []
    for p in pages:
        out = layout(p["slug"], p["title"], p["desc"], p["body"], p.get("active", ""), p.get("solid", False), p.get("jsonld"))
        fn = os.path.join(ROOT, f'{p["slug"]}.html')
        with open(fn, "w", encoding="utf-8") as f:
            f.write(out)
        written.append(p["slug"])
    # sitemap & robots
    urls = "".join(
        f"<url><loc>{C.SITE_URL}{'' if s == 'index' else s + '.html'}</loc><changefreq>monthly</changefreq><priority>{'1.0' if s == 'index' else '0.8'}</priority></url>"
        for s in written if s != "404")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {C.SITE_URL}sitemap.xml\n")
    print("Built:", ", ".join(written))


if __name__ == "__main__":
    main()
