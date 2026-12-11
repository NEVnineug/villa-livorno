# -*- coding: utf-8 -*-
"""Content of the Villa LIVORNO site.

Every fact here comes from the hotel's own website villa-livorno.com
(home, rooms, services, gallery, booking, rules, contacts). Do not add
numbers or claims the hotel has not published.
"""
import json
from urllib.parse import quote

SITE_URL = "https://villa-livorno.com/"

PHONE_BOOK = "+38 (097) 489-20-20"       # відділ бронювання
PHONE_BOOK_TEL = "+380974892020"
PHONE_MSG = "+38 (050) 489-20-20"        # рецепція
PHONE_MSG_TEL = "+380504892020"
EMAIL = "booking.depart@gmail.com"       # e-mail відділу бронювання (правила бронювання)
TELEGRAM = "https://t.me/VillaLivorno"
INSTAGRAM = "https://www.instagram.com/villa.livorno/"
ADDRESS_HTML = "вулиця Стаїще, 489<br>Поляниця, Івано-Франківська обл.<br>78593, Україна"
ADDRESS_LINE = "вулиця Стаїще, 489, Поляниця, Івано-Франківська область, 78593"
MAPS_QUERY = "Villa Livorno, вулиця Стаїще 489, Поляниця"
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=" + quote(MAPS_QUERY)
MAP_EMBED = "https://www.google.com/maps?q=" + quote(MAPS_QUERY) + "&output=embed&hl=uk"

# Room categories exactly as on villa-livorno.com/rooms (size, capacity)
ROOMS = [
    dict(id="standard", name="Стандарт двомісний", cat="Стандарт", area=19, guests=2, key="room-standard", n=4,
         lead="Компактний і затишний номер для двох — коли головне в поїздці гори, басейн і баня."),
    dict(id="standard-plus", name="Стандарт двомісний збільшений", cat="Стандарт", area=24, guests=2, key="room-standard-plus", n=4,
         lead="Той самий формат для двох, але просторіший — 24 м²."),
    dict(id="standard-improved", name="Покращений двомісний Стандарт", cat="Стандарт", area=24, guests=2, key="room-standard-improved", n=4,
         lead="Покращений двомісний номер площею 24 м² для пари."),
    dict(id="attic-junior", name="Покращений напівлюкс", cat="Напівлюкс · мансарда", area=24, guests=2, key="room-attic-junior", n=3,
         lead="Затишний напівлюкс під дахом вілли з мансардною стелею — атмосферний номер для двох."),
    dict(id="family", name="Стандарт сімейний", cat="Сімейний", area=24, guests=3, key="room-family", n=6,
         lead="Сімейний номер на трьох гостей — для батьків з дитиною."),
    dict(id="triple", name="Стандарт тримісний", cat="Стандарт", area=32, guests=3, key="room-triple", n=4,
         lead="Просторий тримісний номер площею 32 м² — для родини чи компанії друзів."),
    dict(id="family-improved", name="Сімейний тримісний покращений", cat="Сімейний", area=32, guests=3, key="room-family-improved", n=5,
         lead="Покращений сімейний номер на 32 м² з окремою зоною відпочинку."),
    dict(id="attic-suite", name="Напівлюкс у мансарді", cat="Напівлюкс · мансарда", area=32, guests=3, key="room-attic-suite", n=7,
         lead="Просторий мансардний напівлюкс на трьох — 32 м² під дерев'яними балками даху."),
    dict(id="suite", name="Люкс", cat="Люкс", area=45, guests=3, key="room-suite", n=7,
         lead="45 м² простору: спальня і велика зона відпочинку з диваном та кріслами."),
    dict(id="suite-improved", name="Люкс покращений", cat="Люкс", area=45, guests=3, key="room-suite-improved", n=5,
         lead="Найвища категорія вілли — покращений люкс площею 45 м²."),
]
for r in ROOMS:
    r["photos"] = [f'{r["key"]}-{i}' for i in range(1, r["n"] + 1)]

FACTS_RULES = [
    ("15:00", "заїзд у день прибуття"),
    ("12:00", "виїзд у день від'їзду"),
    ("20%", "передоплата для гарантованого бронювання"),
    ("14 днів", "до заїзду — повернення 100% передоплати при скасуванні"),
]

FAQ_MAIN = [
    ("Як далеко від вілли до Буковеля?",
     "Villa LIVORNO розташована в Поляниці, за 1,7 км від гірськолижного курорту «Буковель». "
     "<a href=\"contacts.html\">Як дістатися →</a>"),
    ("Коли працює басейн і яка температура води?",
     "Відкритий басейн працює щодня з 10:00 до 22:00, температура води — 28–30°. Басейн теплий і працює в будь-яку погоду."),
    ("О котрій заїзд і виїзд?",
     "Заїзд — з 15:00, виїзд — до 12:00. Ранній заїзд або пізній виїзд можливі за тарифом 150 грн за годину."),
    ("Як гарантувати бронювання і чи можна його скасувати?",
     "Бронювання стає гарантованим після передоплати 20%. Якщо скасувати більше ніж за 14 днів до заїзду, передоплата повертається повністю. "
     "<a href=\"booking.html#rules\">Усі правила →</a>"),
    ("Чи можна з домашніми тваринами?",
     "На жаль, розміщення з домашніми улюбленцями у готелі не дозволяється."),
    ("Чи є парковка і де сушити лижі?",
     "Так: безкоштовна парковка на 15 відкритих і 11 критих місць. Для лиж і спорядження є окреме приміщення для сушіння."),
    ("Чи є чим зайняти дітей?",
     "Так, у віллі є дитяча кімната — окремий простір з розвагами поруч із рестораном."),
]

HOTEL_LD = {
    "@context": "https://schema.org",
    "@type": "Hotel",
    "name": "Villa LIVORNO",
    "alternateName": "Вілла Ліворно",
    "url": SITE_URL,
    "logo": SITE_URL + "assets/img/apple-touch-icon.png",
    "telephone": PHONE_BOOK_TEL,
    "email": EMAIL,
    "image": SITE_URL + "assets/photos/hero.jpg",
    "description": "Готель в італійському стилі в Поляниці, за 1,7 км від курорту «Буковель»: 33 номери, відкритий басейн з теплою водою, баня на дровах, чани, ресторан на 70 місць, дитяча кімната.",
    "numberOfRooms": 33,
    "checkinTime": "15:00",
    "checkoutTime": "12:00",
    "petsAllowed": False,
    "sameAs": [INSTAGRAM, TELEGRAM],
    "address": {"@type": "PostalAddress", "streetAddress": "вулиця Стаїще, 489", "addressLocality": "Поляниця",
                "addressRegion": "Івано-Франківська область", "postalCode": "78593", "addressCountry": "UA"},
    "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in [
        "Відкритий басейн з підігрівом", "Баня на дровах", "Чан-джакузі", "Ресторан",
        "Дитяча кімната", "Безкоштовна парковка", "Приміщення для сушіння лиж"]],
}


def room_card(h, r, i):
    ic = h["icon"]
    return f'''
<article class="room-card reveal" style="--d:{(i % 3) * .08:.2f}s">
  <a href="rooms.html#{r["id"]}" tabindex="-1" aria-hidden="true">{h["media"]("room", r["photos"][0], "Номер «" + r["name"] + "» у Villa LIVORNO", seed=10 + i, sizes="(min-width:1100px) 400px, (min-width:700px) 46vw, 82vw")}</a>
  <div class="room-card__body">
    <div class="room-card__top"><span class="room-card__cat">{r["cat"]}</span></div>
    <h3><a href="rooms.html#{r["id"]}" style="text-decoration:none">{r["name"]}</a></h3>
    <ul class="specs">
      <li>{ic("area")}{r["area"]} м²</li>
      <li>{ic("guests")}{"для двох" if r["guests"] == 2 else "для трьох"}</li>
    </ul>
    <div class="room-card__actions">
      <a class="link-arrow" href="rooms.html#{r["id"]}">{len(r["photos"])} фото</a>
      <a class="btn btn--sm" href="booking.html?room={quote(r["name"])}">Забронювати</a>
    </div>
  </div>
</article>'''


def lb_set(set_id, items):
    """JSON photo set for the lightbox: items = [(photo, caption)]."""
    data = [{"src": f"assets/photos/{p}.jpg", "caption": c} for p, c in items]
    return f'<script type="application/json" id="lb-{set_id}">{json.dumps(data, ensure_ascii=False)}</script>'


def photo_btn(h, scene, photo, alt, set_id, index, sizes="50vw", extra=""):
    return (f'<button class="media-btn" type="button" data-lb-set="{set_id}" data-lb-index="{index}" '
            f'aria-label="Відкрити фото: {h["esc"](alt)}">{h["media"](scene, photo, alt, sizes=sizes)}{extra}</button>')


# ====================================================================== pages
def pages(h):
    M, ic, A = h["media"], h["icon"], h["ARROW"]
    out = []

    # ------------------------------------------------------------- HOME
    rooms_rail = "".join(room_card(h, r, i) for i, r in enumerate(ROOMS))
    services = [
        ("leisure.html#banya", "banya", "Баня на дровах", "Справжній жар від дров і зона відпочинку.", ["до 6 гостей", "16:00–21:00"]),
        ("leisure.html#chan", "chan", "Чани-джакузі", "Гаряча вода на терасі з неперевершеним краєвидом.", ["до 4 гостей", "взимку"]),
        ("leisure.html#restaurant", "restaurant", "Ресторан", "Українська та європейська кухня просто у віллі.", ["70 місць"]),
        ("leisure.html#events", "wedding", "Весілля та свята", "Популярна локація для пропозиції руки й серця, весіль і днів народження.", ["корпоративи", "дні народження"]),
        ("leisure.html#kids", "kids-room", "Дитяча кімната", "Окремий простір з розвагами — улюблене місце дітлахів.", ["поруч з рестораном"]),
        ("leisure.html#parking", "parking", "Паркінг і лижі", "Безкоштовна парковка та приміщення для сушіння лиж.", ["15 відкритих", "11 критих"]),
    ]
    svc_html = "".join(
        f'<a class="svc reveal" style="--d:{(i % 3) * .08:.2f}s" href="{href}">{M("evening", photo, title, sizes="(min-width:1100px) 400px, (min-width:700px) 50vw, 100vw")}'
        f'<div class="svc__body"><h3>{title}</h3><p>{text}</p><div class="svc__meta">{"".join(f"<span>{m}</span>" for m in meta)}</div></div></a>'
        for i, (href, photo, title, text, meta) in enumerate(services))

    home = f'''
<section class="hero" aria-labelledby="hero-title">
  {M("dusk", "hero", "Villa LIVORNO взимку: фасад вілли, басейн і засніжені Карпати", seed=7, eager=True)}
  <div class="container hero__inner">
    <p class="hero__kicker reveal-hero" style="--d:.05s">Поляниця · 1,7 км від Буковеля</p>
    <h1 id="hero-title" class="reveal-hero" style="--d:.15s">Куточок <em>Італії</em> в серці Карпат</h1>
    <p class="hero__sub reveal-hero" style="--d:.3s">Вишуканість італійського стилю та спокійний гірський відпочинок: 33 номери з видом на гори, відкритий басейн з теплою водою, баня на дровах, чани й ресторан.</p>
    <div class="hero__actions reveal-hero" style="--d:.45s">
      <a class="btn" href="booking.html">Забронювати онлайн {A}</a>
      <a class="btn btn--light" href="rooms.html">Переглянути номери</a>
    </div>
  </div>
  <div class="hero__facts">
    <div class="container">
      <ul class="facts">
        <li><strong>1,7 км</strong><span>до курорту «Буковель»</span></li>
        <li><strong>28–30°</strong><span>вода в басейні, щодня 10:00–22:00</span></li>
        <li><strong>33</strong><span>номери — близько 90 гостей</span></li>
        <li><strong>26</strong><span>безкоштовних паркомісць, з них 11 критих</span></li>
      </ul>
    </div>
  </div>
</section>

<div class="hero-booking"><div class="container">{h["quickbook"]()}</div></div>

<section class="section" aria-labelledby="about-title">
  <div class="container split">
    <div class="intro-media reveal">
      {M("evening", "villa-evening", "Фасад Villa LIVORNO ввечері", cls="media--arch", seed=21, sizes="(min-width:960px) 30vw, 60vw")}
      {M("morning", "villa-summer", "Villa LIVORNO влітку: басейн і вид на гори", cls="media--round", seed=22, sizes="(min-width:960px) 20vw, 40vw")}
      <div class="intro-badge" aria-hidden="true"><div><strong>1,7</strong><span>км до<br>Буковеля</span></div></div>
    </div>
    <div class="prose reveal" style="--d:.1s">
      <span class="eyebrow">Офіційний сайт Villa LIVORNO</span>
      <h2 id="about-title">Італійська гостинність у Карпатах</h2>
      <p class="lead">Villa LIVORNO обрала за взірець італійську досконалість: це тихе місце для поціновувачів італійського сервісу та гостинності — за 1,7 км від курорту «Буковель».</p>
      <p>З вікон наших номерів відкриваються гірські вершини та величні ліси — ідеальне тло для ранкової кави. Завдяки плануванню вілла комфортно приймає близько 90 гостей: закоханих пар, сімей, великих компаній друзів і навіть ділових партнерів.</p>
      <ul class="checklist">
        <li>{ic("check")}<span><b>Теплий басейн під відкритим небом</b> — працює в будь-яку погоду.</span></li>
        <li>{ic("check")}<span><b>Банька на дровах і чан-джакузі</b> з неперевершеним краєвидом.</span></li>
        <li>{ic("check")}<span><b>Ресторан</b> з надзвичайно смачними стравами української та європейської кухонь.</span></li>
        <li>{ic("check")}<span><b>Для малечі</b> — окремий простір, сповнений розвагами.</span></li>
      </ul>
    </div>
  </div>
</section>

<section class="section section--sand" aria-labelledby="rooms-title" data-rail>
  <div class="container">
    <div class="row-between" style="margin-bottom:var(--space-5)">
      <div class="section-head reveal" style="margin:0">
        <span class="eyebrow">Номери</span>
        <h2 id="rooms-title">10 категорій номерів — від 19 до 45<span class="u">&nbsp;м²</span></h2>
      </div>
      <div class="rail-controls reveal">
        <button class="rail-btn" type="button" data-prev aria-label="Попередні номери">{ic("chev-l")}</button>
        <button class="rail-btn" type="button" data-next aria-label="Наступні номери">{ic("chev-r")}</button>
      </div>
    </div>
    <div class="rooms-rail" tabindex="0" aria-label="Категорії номерів">{rooms_rail}</div>
    <div class="row-between mt-4">
      <p class="muted" style="max-width:56ch">Актуальні ціни та вільні номери на ваші дати — в онлайн-бронюванні або у відділі бронювання.</p>
      <a class="link-arrow" href="rooms.html">Порівняти всі номери {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="feature" aria-labelledby="pool-title">
  {M("pool", "pool-winter", "Відкритий басейн Villa LIVORNO взимку", seed=41)}
  <div class="container feature__inner">
    <span class="eyebrow reveal">Відкритий басейн</span>
    <h2 id="pool-title" class="reveal">Тепла вода просто неба — навіть коли довкола сніг</h2>
    <p class="lead reveal">Теплий басейн під відкритим небом працює в будь-яку погоду: плавайте з видом на Карпати після катання на лижах чи прогулянки горами.</p>
    <ul class="metrics reveal">
      <li><strong>28–30°</strong><span>температура води</span></li>
      <li><strong>10–22</strong><span>години роботи щодня</span></li>
    </ul>
    <div class="reveal"><a class="btn btn--light" href="leisure.html#pool">Детальніше про басейн {A}</a></div>
  </div>
</section>

<section class="section" aria-labelledby="exp-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div><span class="eyebrow">Послуги готелю</span><h2 id="exp-title" class="mt-2">Відпочинок, який не потребує виїзду з території</h2></div>
      <p class="lead">Баня, чани, ресторан, дитяча кімната та свята — усе на території вілли.</p>
    </div>
    <div class="svc-grid">{svc_html}</div>
  </div>
</section>

<section class="section section--dark" aria-label="Про Villa LIVORNO">
  <div class="container brand-quote reveal">
    <img src="assets/img/logo-gold.png" alt="" width="84" height="84" loading="lazy">
    <div class="ornament" aria-hidden="true"><span></span></div>
    <blockquote>«Позбавимо втоми — <em>відновимо сили!</em>»</blockquote>
    <p>Цілюще карпатське повітря, тиша Поляниці та італійська гостинність — щоб ви повернулися додому відпочилими.</p>
    <a class="btn" href="booking.html">Обрати дати {A}</a>
  </div>
</section>

<section class="section section--sand" id="booking" aria-labelledby="lead-title">
  <div class="container lead-block">
    <div class="reveal">
      <span class="eyebrow">Бронювання</span>
      <h2 id="lead-title" class="mt-2">Бронюйте напряму у готелю</h2>
      <p class="lead mt-3">Оберіть номер в онлайн-бронюванні або залиште заявку — відділ бронювання допоможе з вибором.</p>
      <ol class="steps mt-5">
        <li><div><h4>Заявка</h4><p>Онлайн, телефоном чи в месенджері: дати, кількість гостей, вік дітей.</p></div></li>
        <li><div><h4>Підтвердження</h4><p>Готель підтверджує бронювання протягом 24 годин; телефоном — одразу під час розмови.</p></div></li>
        <li><div><h4>Гарантія</h4><p>Передоплата 20% — і номер гарантовано за вами. Скасування більш ніж за 14 днів — повернення 100%.</p></div></li>
      </ol>
      <div class="messengers mt-5">{h["messengers"]()}</div>
    </div>
    <div class="reveal" style="--d:.1s">{h["lead_form"]("home-form", "Перевірити наявність")}</div>
  </div>
</section>

<section class="section" aria-labelledby="faq-title">
  <div class="container split" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">Питання та відповіді</span>
      <h2 id="faq-title" class="mt-2">Коротко про головне</h2>
      <p class="lead mt-3">Не знайшли відповідь? Зателефонуйте — відділ бронювання підкаже.</p>
      <a class="btn btn--ghost mt-4" href="tel:{PHONE_BOOK_TEL}">{ic("phone")} {PHONE_BOOK}</a>
    </div>
    <div class="reveal" style="--d:.1s">{h["faq"](FAQ_MAIN)}</div>
  </div>
</section>

<section class="section section--sand" aria-labelledby="loc-title">
  <div class="container location">
    <div class="reveal">
      <span class="eyebrow">Як нас знайти</span>
      <h2 id="loc-title" class="mt-2">Поляниця, вулиця Стаїще, 489</h2>
      <ul class="contact-list mt-4">
        <li><span class="ic">{ic("pin")}</span><div><small>Адреса</small><b>{ADDRESS_LINE}</b></div></li>
        <li><span class="ic">{ic("phone")}</span><div><small>Відділ бронювання</small><a href="tel:{PHONE_BOOK_TEL}">{PHONE_BOOK}</a></div></li>
        <li><span class="ic">{ic("phone")}</span><div><small>Рецепція</small><a href="tel:{PHONE_MSG_TEL}">{PHONE_MSG}</a></div></li>
        <li><span class="ic">{ic("telegram")}</span><div><small>Telegram</small><a href="{TELEGRAM}" target="_blank" rel="noopener">@VillaLivorno</a></div></li>
      </ul>
      <div class="ext-links mt-4">
        <a class="btn btn--ghost btn--sm" href="{MAPS_LINK}" target="_blank" rel="noopener">{ic("route")} Прокласти маршрут</a>
        <a class="btn btn--ghost btn--sm" href="contacts.html">Усі контакти</a>
      </div>
    </div>
    {map_block(h)}
  </div>
</section>
'''
    out.append(dict(slug="index", title="Villa LIVORNO — готель у Поляниці за 1,7 км від Буковеля | Офіційний сайт",
                    desc="Офіційний сайт Villa LIVORNO: готель в італійському стилі за 1,7 км від Буковеля. 33 номери, теплий відкритий басейн 28–30°, баня на дровах, чани, ресторан, дитяча кімната. Онлайн-бронювання.",
                    body=home, active="", jsonld=[HOTEL_LD]))

    # ------------------------------------------------------------- ROOMS
    rows, sets = [], []
    for i, r in enumerate(ROOMS):
        set_id = "room-" + r["id"]
        sets.append(lb_set(set_id, [(p, f'{r["name"]} — фото {k + 1}') for k, p in enumerate(r["photos"])]))
        ph = r["photos"]
        more = f'<span class="more-photos">{ic("area")}Усі фото · {len(ph)}</span>'
        rows.append(f'''
<article class="room-row" id="{r["id"]}">
  <div class="room-row__media reveal">
    {photo_btn(h, "room", ph[0], "Номер «" + r["name"] + "»", set_id, 0, "(min-width:960px) 36vw, 66vw", more)}
    {photo_btn(h, "room", ph[1], "Номер «" + r["name"] + "», інший ракурс", set_id, 1, "(min-width:960px) 18vw, 33vw")}
    {photo_btn(h, "room", ph[2], "Номер «" + r["name"] + "», деталі", set_id, 2, "(min-width:960px) 18vw, 33vw")}
  </div>
  <div class="reveal" style="--d:.1s">
    <span class="room-row__index">{i + 1:02d} / {len(ROOMS)} · {r["cat"]}</span>
    <h2>{r["name"]}</h2>
    <dl class="room-row__specs">
      <div><dt>Площа</dt><dd>{r["area"]}<span class="u">м²</span></dd></div>
      <div><dt>Гостей</dt><dd>{r["guests"]}</dd></div>
      <div><dt>Фото</dt><dd>{len(ph)}</dd></div>
    </dl>
    <p class="lead">{r["lead"]}</p>
    <div class="room-row__actions">
      <a class="btn" href="booking.html?room={quote(r["name"])}">Перевірити ціну і дати {A}</a>
      <a class="btn btn--ghost" href="tel:{PHONE_BOOK_TEL}">{ic("phone")} Подзвонити</a>
    </div>
  </div>
</article>''')
    table_rows = "".join(
        f'<tr><th scope="row"><a href="#{r["id"]}" style="text-decoration:none">{r["name"]}</a></th><td>{r["cat"]}</td><td>{r["area"]} м²</td><td>{r["guests"]}</td>'
        f'<td><a class="link-arrow" href="booking.html?room={quote(r["name"])}">Бронювати</a></td></tr>' for r in ROOMS)
    rooms_body = f'''
{h["page_hero"]("Номери з видом на гори", "10 категорій — від затишного «Стандарту» на 19 м² до «Люксу» площею 45 м². 33 номери, близько 90 гостей одночасно.", ["Номери"], scene="room", photo="room-suite-2", seed=5, eyebrow="Види номерів та зручності")}
<div class="hero-booking"><div class="container">{h["quickbook"]()}</div></div>

<section class="section section--tight" aria-labelledby="cmp-title">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">Порівняння</span><h2 id="cmp-title">Усі категорії на одному екрані</h2>
      <p class="lead">Натисніть на назву, щоб перейти до фото номера.</p></div>
    <div class="table-wrap reveal">
      <table class="compare">
        <caption class="visually-hidden">Порівняння категорій номерів Villa LIVORNO</caption>
        <thead><tr><th scope="col">Номер</th><th scope="col">Категорія</th><th scope="col">Площа</th><th scope="col">Гостей</th><th scope="col"><span class="visually-hidden">Дія</span></th></tr></thead>
        <tbody>{table_rows}</tbody>
      </table>
    </div>
  </div>
</section>

<section class="section section--sand" aria-label="Категорії номерів">
  <div class="container">{"".join(rows)}</div>
</section>
{"".join(sets)}
{h["cta_band"]("Не впевнені, який номер обрати?", "Розкажіть, скільки вас і на які дати плануєте поїздку — відділ бронювання підбере оптимальний варіант.", photo="lounge-room")}
'''
    out.append(dict(slug="rooms", title="Номери готелю Villa LIVORNO — 10 категорій, фото | Поляниця, Буковель",
                    desc="Номери Villa LIVORNO з фото: Стандарт двомісний 19 м², збільшений і покращений Стандарт, напівлюкси в мансарді, сімейні, Люкс і Люкс покращений 45 м². Онлайн-бронювання.",
                    body=rooms_body, active="rooms.html"))

    # ------------------------------------------------------------- SERVICES (leisure)
    def info_row(rid, eyebrow, title, lead, photo, alt, kv=None, extra="", arch=False, set_items=None):
        kv_html = ""
        if kv:
            kv_html = '<ul class="kv">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in kv) + "</ul>"
        media_html = M("evening", photo, alt, cls="media--arch" if arch else "", sizes="(min-width:960px) 45vw, 100vw")
        if set_items:
            media_html = photo_btn(h, "evening", photo, alt, "svc-" + rid, 0, "(min-width:960px) 45vw, 100vw",
                                   f'<span class="more-photos">{ic("area")}Фото · {len(set_items)}</span>')
            media_html = media_html.replace('class="media"', 'class="media' + (' media--arch' if arch else '') + '"')
        return f'''
    <article class="info-row" id="{rid}">
      <div class="info-row__media reveal">{media_html}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">{eyebrow}</span>
        <h2>{title}</h2>
        <div class="prose"><p class="lead">{lead}</p></div>
        {kv_html}{extra}
      </div>
    </article>'''

    svc_sets = {
        "pool": [("pool-winter", "Басейн взимку"), ("pool-summer", "Басейн влітку"), ("pool-night", "Басейн увечері"), ("pool-lights", "Підсвітка басейну"), ("pool-evening", "Басейн і баня")],
        "banya": [("banya", "Парна"), ("banya-lounge", "Зона відпочинку"), ("banya-table", "Стіл у бані"), ("banya-fire", "Камін"), ("banya-steam", "Парна"), ("banya-venik", "Віники"), ("banya-sofa", "Відпочинок"), ("banya-decor", "Інтер'єр"), ("banya-outside", "Баня і басейн")],
        "chan": [("chan", "Чан з видом на гори"), ("chan-view", "Чан на терасі"), ("chan-fire", "Чан увечері"), ("chan-terrace", "Тераса"), ("chan-steam", "Пара над чаном"), ("chan-snow", "Тераса взимку"), ("chan-water", "Гаряча вода")],
        "restaurant": [("restaurant", "Зала ресторану"), ("restaurant-hall", "Ресторан"), ("restaurant-booths", "Дивани"), ("restaurant-red", "Святкова сервіровка"), ("restaurant-blue", "Вечірня зала"), ("restaurant-evening", "Вечеря"), ("restaurant-champagne", "Святковий стіл"), ("restaurant-buffet", "Банкет"), ("restaurant-tables", "Зала"), ("restaurant-wine", "Меню")],
        "events": [("wedding", "Романтична церемонія"), ("romance-gazebo", "Альтанка для пропозиції"), ("restaurant-red", "Святкова зала")],
    }
    sets_html = "".join(lb_set("svc-" + k, v) for k, v in svc_sets.items())
    leisure_body = f'''
{h["page_hero"]("Послуги готелю", "Теплий басейн, баня на дровах, чани, ресторан, дитяча кімната і свята — усе на території вілли, за 1,7 км від Буковеля.", ["Послуги"], scene="pool", photo="pool-night", seed=8, eyebrow="Villa LIVORNO")}
<nav class="subnav" aria-label="Розділи сторінки"><div class="container"><ul>
  <li><a href="#pool">Басейн</a></li><li><a href="#banya">Баня</a></li><li><a href="#chan">Чани</a></li>
  <li><a href="#restaurant">Ресторан</a></li><li><a href="#events">Весілля та свята</a></li><li><a href="#kids">Дитяча кімната</a></li><li><a href="#parking">Паркінг і лижі</a></li>
</ul></div></nav>

<section class="section">
  <div class="container info-blocks">
    {info_row("pool", "01 · Басейн", "Відкритий басейн з теплою водою", "Теплий басейн під відкритим небом працює в будь-яку погоду — і в морозний вечір, і в літній день.", "pool-summer", "Відкритий басейн Villa LIVORNO влітку", kv=[("28–30°", "температура води"), ("10:00–22:00", "щодня"), ("Будь-яка", "погода")], set_items=svc_sets["pool"])}
    {info_row("banya", "02 · Баня", "Банька на дровах", "Справжня парна на дровах і затишна зона відпочинку — щоб зігрітися після дня на схилах.", "banya", "Парна бані на дровах", kv=[("до 6", "гостей одночасно"), ("16:00–21:00", "час роботи")], arch=True, set_items=svc_sets["banya"], extra=f'<div class="mt-4"><a class="btn btn--ghost" href="booking.html?topic=Баня#booking-form">Запитати про баню {A}</a></div>')}
    {info_row("chan", "03 · Чани", "Чани-джакузі з краєвидом", "Гаряча вода на терасі, морозне гірське повітря і неперевершений вид на Карпати.", "chan", "Чан-джакузі на терасі з видом на гори", kv=[("до 4", "гостей одночасно"), ("Взимку", "сезон роботи")], set_items=svc_sets["chan"], extra=f'<div class="mt-4"><a class="btn btn--ghost" href="booking.html?topic=Чан#booking-form">Запитати про чан {A}</a></div>')}
    {info_row("restaurant", "04 · Ресторан", "Українська та європейська кухня", "Ресторан на території вілли з надзвичайно смачними стравами — для щоденних сніданків і вечерь, корпоративних вечерь, днів народження та весіль.", "restaurant", "Зала ресторану Villa LIVORNO", kv=[("70", "посадкових місць")], set_items=svc_sets["restaurant"], extra=f'<div class="mt-4"><a class="btn btn--ghost" href="booking.html?topic=Ресторан%20або%20банкет#booking-form">Запит на банкет {A}</a></div>')}
    {info_row("events", "05 · Події", "Весілля, пропозиції та свята", "Популярна локація для пропозиції руки й серця: дуже гарний краєвид і дуже смачний ресторан. Проводимо весільні церемонії, корпоративні вечері та дні народження.", "wedding", "Романтична церемонія у Villa LIVORNO", arch=True, set_items=svc_sets["events"], extra=f'<div class="mt-4"><a class="btn" href="booking.html?topic=Весілля%20або%20свято#booking-form">Обговорити подію {A}</a></div>')}
    {info_row("kids", "06 · Для дітей", "Дитяча кімната", "Окремий простір, сповнений розвагами та веселощами, — улюблене місце дітлахів. Знаходиться біля ресторану, тож батьки можуть спокійно повечеряти.", "kids-room", "Дитяча кімната Villa LIVORNO")}
    {info_row("parking", "07 · Практично", "Паркінг і сушарка для лиж", "Безкоштовна зона парковки для авто та спеціальне приміщення для сушіння лиж і спорядження.", "parking", "Безкоштовна парковка Villa LIVORNO", kv=[("15", "відкритих місць"), ("11", "критих місць"), ("1,7 км", "до Буковеля")])}
  </div>
</section>
{sets_html}
{h["cta_band"](photo="pool-lights")}
'''
    out.append(dict(slug="leisure", title="Послуги: басейн, баня, чани, ресторан, весілля — Villa LIVORNO, Буковель",
                    desc="Послуги Villa LIVORNO: теплий відкритий басейн 28–30° (10:00–22:00), баня на дровах до 6 гостей, чани до 4 гостей, ресторан на 70 місць, весілля і свята, дитяча кімната, безкоштовний паркінг.",
                    body=leisure_body, active="leisure.html"))

    # ------------------------------------------------------------- GALLERY
    G = []
    hotel = [("hero", "Вілла взимку"), ("villa-evening", "Фасад увечері"), ("villa-night", "Вілла вночі"), ("villa-summer", "Вілла влітку"), ("hero-summer", "Вілла і басейн влітку"), ("villa-winter", "Вілла взимку"), ("reception", "Вхід на рецепцію"), ("parking", "Паркінг"), ("parking-2", "Паркінг")]
    G += [("hotel", "Готель", p, c) for p, c in hotel]
    G += [("pool", "Басейн", p, c) for p, c in svc_sets["pool"]]
    G += [("spa", "Баня і чани", p, c) for p, c in svc_sets["banya"][:8] + svc_sets["chan"]]
    G += [("restaurant", "Ресторан", p, c) for p, c in svc_sets["restaurant"]]
    for r in ROOMS:
        G += [("rooms", "Номери", p, r["name"]) for p in r["photos"][:2]]
    G += [("events", "Свята", p, c) for p, c in svc_sets["events"][:2]] + [("events", "Свята", "kids-room", "Дитяча кімната")]
    cats = [("all", "Усі"), ("hotel", "Готель"), ("rooms", "Номери"), ("pool", "Басейн"), ("spa", "Баня і чани"), ("restaurant", "Ресторан"), ("events", "Свята і діти")]
    filt = "".join(f'<button class="filter-btn" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in cats)
    items = "".join(
        f'<button class="g-item reveal" type="button" data-cat="{cat}" data-caption="{h["esc"](cap)}" data-full="assets/photos/{photo}.jpg" aria-label="Відкрити фото: {h["esc"](cap)}">'
        f'{M("evening", photo, "Villa LIVORNO — " + cap, seed=80 + i, sizes="(min-width:1024px) 400px, (min-width:640px) 50vw, 100vw")}</button>'
        for i, (cat, label, photo, cap) in enumerate(G))
    gallery_body = f'''
{h["page_hero"]("Фотогалерея готелю", "Номери, басейн, баня і чани, ресторан та сама вілла — взимку і влітку.", ["Галерея"], scene="morning", photo="villa-night", seed=9, eyebrow=f"{len(G)} фото")}
<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Фільтр галереї">{filt}</div>
    <div class="gallery">{items}</div>
    <p class="muted mt-4">Більше фото — в Instagram <a href="{INSTAGRAM}" target="_blank" rel="noopener">@villa.livorno</a>.</p>
  </div>
</section>
{h["cta_band"]("Хочете побачити все наживо?", "Оберіть дати — і ми підберемо номер з видом на гори.", photo="hero-summer")}
'''
    out.append(dict(slug="gallery", title="Фотогалерея Villa LIVORNO — номери, басейн, баня, ресторан",
                    desc="Фото Villa LIVORNO у Поляниці: усі категорії номерів, відкритий басейн з підігрівом, баня на дровах і чани, ресторан, вілла взимку та влітку.",
                    body=gallery_body, active="gallery.html"))

    # ------------------------------------------------------------- BOOKING
    rules_grid = "".join(f"<div><b>{a}</b><span>{b}</span></div>" for a, b in FACTS_RULES)
    rules_faq = [
        ("1. Порядок бронювання",
         "Бронювання здійснюється через відділ бронювання: за заявкою, електронною поштою <a href=\"mailto:" + EMAIL + "\">" + EMAIL + "</a> або телефоном. У заявці вкажіть:"
         "<ul><li>прізвище та ім'я гостя;</li><li>дату і час заїзду та виїзду;</li><li>кількість номерів;</li><li>кількість дорослих і дітей та вік дітей;</li><li>громадянство;</li><li>e-mail і телефон для зв'язку.</li></ul>"
         "Без цієї інформації готель може відмовити в підтвердженні заявки. Готель підтверджує або відхиляє заявку протягом 24 годин (електронною поштою або телефоном). "
         "При бронюванні телефоном наявність вільного номера повідомляють одразу під час розмови. Заявку підтверджують лише за наявності вільних номерів обраної категорії; "
         "з моменту підтвердження номер вважається попередньо заброньованим."),
        ("2. Гарантоване бронювання",
         "Передоплата — спосіб гарантії та підтвердження наміру відвідати готель. Бронювання стає гарантованим після передоплати 20% вартості послуг згідно з виставленим рахунком. "
         "Гарантоване бронювання зберігається за гостем до 12:00 наступної доби від дня заїзду. Усі інші випадки бронювання вважаються негарантованими."),
        ("3. Скасування та зміни",
         "Скасуванням вважається зменшення кількості гостей, повна або часткова відмова від послуг із заявки. Скасувати бронювання можна лише письмово електронною поштою або дзвінком у відділ бронювання. "
         "<ul><li>Більше ніж за 14 днів до заїзду — передоплата повертається на 100%.</li><li>Менше ніж за 14 днів або в разі незаїзду — передоплата не повертається (штраф 100% передоплати).</li>"
         "<li>Один раз можна змінити гарантоване бронювання, якщо до заїзду не менше 7 днів: перенести дати на вільні до кінця поточного сезону, змінити категорію номера та кількість гостей зі збереженням передоплати.</li></ul>"),
        ("4. Поселення і розрахунковий час",
         "<ul><li>Під час заїзду пред'явіть документ, що посвідчує особу (і вік дітей), та підтвердження бронювання.</li>"
         "<li>Неповнолітні поселяються лише за письмовою згодою батьків.</li>"
         "<li>Заїзд — з 15:00; ранній заїзд — 150 грн за годину.</li><li>Виїзд — до 12:00; пізній виїзд — 150 грн за годину.</li>"
         "<li>Під час поселення оплачується 100% вартості проживання за весь заброньований період; остаточний розрахунок — у готелі.</li>"
         "<li>У разі дострокового виїзду кошти за оплачені дні не повертаються.</li>"
         "<li>Розміщення з домашніми улюбленцями не дозволяється.</li>"
         "<li>Щоб продовжити проживання, зверніться у відділ бронювання не пізніше ніж за 24 години до кінця строку.</li></ul>"),
    ]
    booking_body = f'''
{h["page_hero"]("Бронювання номерів", "Оберіть дати й номер онлайн — або залиште заявку, і відділ бронювання підтвердить її протягом 24 годин.", ["Бронювання"], scene="evening", photo="reception", seed=12, eyebrow="Офіційне бронювання Villa LIVORNO")}
<section class="section section--sand" aria-labelledby="online-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div><span class="eyebrow">Онлайн-бронювання</span><h2 id="online-title" class="mt-2">Ціни та вільні номери на ваші дати</h2></div>
      <p class="lead">Оберіть дати, кількість гостей і номер — система покаже актуальні ціни та наявність.</p>
    </div>
    <div class="engine-wrap reveal">
      <div class="engine-loading"><div><div class="spinner" aria-hidden="true"></div><div data-engine-msg role="status"><p>Завантажуємо онлайн-бронювання…</p></div></div></div>
      <div id="be-booking-form"></div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="req-title">
  <div class="container lead-block lead-block--form-first">
    <div class="reveal" style="--d:.1s">{h["lead_form"]("booking-form", "Заявка на бронювання", "Зручніше, щоб вам допомогли з вибором? Залиште заявку — відділ бронювання зв'яжеться з вами. Поля з * обов'язкові.", cta="Надіслати заявку")}</div>
    <div class="reveal">
      <span class="eyebrow">Або напряму</span>
      <h2 id="req-title" class="mt-2" style="font-size:clamp(2rem,1.5rem + 1.6vw,2.8rem)">Відділ бронювання на зв'язку</h2>
      <ul class="contact-list mt-4">
        <li><span class="ic">{ic("phone")}</span><div><small>Відділ бронювання</small><a href="tel:{PHONE_BOOK_TEL}">{PHONE_BOOK}</a><div class="sub">При дзвінку наявність номера повідомляють одразу</div></div></li>
        <li><span class="ic">{ic("phone")}</span><div><small>Рецепція</small><a href="tel:{PHONE_MSG_TEL}">{PHONE_MSG}</a></div></li>
        <li><span class="ic">{ic("mail")}</span><div><small>E-mail</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="ic">{ic("telegram")}</span><div><small>Telegram</small><a href="{TELEGRAM}" target="_blank" rel="noopener">@VillaLivorno</a></div></li>
      </ul>
      <div class="messengers mt-3">{h["messengers"](tel=False)}</div>
    </div>
  </div>
</section>

<section class="section section--sand" aria-labelledby="rules-title" id="rules">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">Правила</span>
      <h2 id="rules-title">Правила бронювання і поселення в готель</h2></div>
    <div class="rules-grid reveal">{rules_grid}</div>
    <div class="mt-5 reveal">{h["faq"](rules_faq)}</div>
  </div>
</section>
'''
    out.append(dict(slug="booking", title="Бронювання Villa LIVORNO онлайн — ціни, правила бронювання і поселення",
                    desc="Забронюйте номер у Villa LIVORNO онлайн або через відділ бронювання +38 (097) 489-20-20. Заїзд з 15:00, виїзд до 12:00, передоплата 20%, безкоштовне скасування більш ніж за 14 днів.",
                    body=booking_body, active="booking.html"))

    # ------------------------------------------------------------- CONTACTS
    contacts_body = f'''
{h["page_hero"]("Карта проїзду та контакти", "Villa LIVORNO — Поляниця, вулиця Стаїще, 489. За 1,7 км від гірськолижного курорту «Буковель».", ["Контакти"], scene="forest", photo="villa-winter", seed=14, eyebrow="Як нас знайти")}
<section class="section">
  <div class="container location">
    <div class="reveal">
      <span class="eyebrow">Зв'язатися з нами</span>
      <h2 class="mt-2" style="font-size:clamp(2rem,1.5rem + 1.6vw,2.8rem)">Відповімо на запитання та допоможемо з бронюванням</h2>
      <ul class="contact-list mt-4">
        <li><span class="ic">{ic("phone")}</span><div><small>Відділ бронювання</small><a href="tel:{PHONE_BOOK_TEL}">{PHONE_BOOK}</a></div></li>
        <li><span class="ic">{ic("phone")}</span><div><small>Рецепція</small><a href="tel:{PHONE_MSG_TEL}">{PHONE_MSG}</a></div></li>
        <li><span class="ic">{ic("mail")}</span><div><small>E-mail відділу бронювання</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="ic">{ic("telegram")}</span><div><small>Telegram</small><a href="{TELEGRAM}" target="_blank" rel="noopener">@VillaLivorno</a></div></li>
        <li><span class="ic">{ic("instagram")}</span><div><small>Instagram</small><a href="{INSTAGRAM}" target="_blank" rel="noopener">@villa.livorno</a></div></li>
        <li><span class="ic">{ic("pin")}</span><div><small>Адреса</small><b>{ADDRESS_LINE}</b><div class="sub">1,7 км до курорту «Буковель» · безкоштовна парковка</div></div></li>
      </ul>
      <div class="messengers mt-4">{h["messengers"]()}</div>
      <div class="ext-links mt-3"><a class="btn btn--ghost btn--sm" href="{MAPS_LINK}" target="_blank" rel="noopener">{ic("route")} Прокласти маршрут у Google Maps</a></div>
    </div>
    {map_block(h, tall=True)}
  </div>
</section>
<section class="section section--sand" aria-labelledby="c-form">
  <div class="container lead-block">
    <div class="reveal">
      <span class="eyebrow">Зворотній зв'язок</span>
      <h2 id="c-form" class="mt-2">Залиште номер — ми передзвонимо</h2>
      <p class="lead mt-3">Підкажемо щодо номерів, дат, бані, ресторану чи святкової події.</p>
    </div>
    <div class="reveal" style="--d:.1s">{h["lead_form"]("contact-form", "Зворотний дзвінок", "Вкажіть ім'я та телефон — відділ бронювання зв'яжеться з вами.", topic="Зворотний дзвінок", with_dates=False, cta="Чекаю на дзвінок")}</div>
  </div>
</section>
'''
    out.append(dict(slug="contacts", title="Контакти Villa LIVORNO — Поляниця, вулиця Стаїще, 489",
                    desc="Контакти Villa LIVORNO: вулиця Стаїще 489, Поляниця. Відділ бронювання +38 (097) 489-20-20, рецепція +38 (050) 489-20-20, booking.depart@gmail.com, Telegram @VillaLivorno.",
                    body=contacts_body, active="contacts.html", jsonld=[HOTEL_LD]))

    # ------------------------------------------------------------- 404
    nf = f'''
<section class="notfound">
  {M("evening", "villa-night", "", seed=99)}
  <div class="inner">
    <h1>404</h1>
    <p style="font-size:1.2rem;max-width:40ch">Схоже, ця стежка загубилася в Карпатах. Сторінку не знайдено.</p>
    <div class="hero__actions" style="justify-content:center;margin-top:.5rem">
      <a class="btn" href="index.html">На головну {A}</a><a class="btn btn--light" href="booking.html">Забронювати</a>
    </div>
  </div>
</section>'''
    out.append(dict(slug="404", title="Сторінку не знайдено — Villa LIVORNO", desc="Сторінку не знайдено.", body=nf))
    return out


def map_block(h, tall=False):
    return f'''
<div class="map-frame reveal" style="{'min-height:520px' if tall else ''}" data-map-src="{MAP_EMBED}">
  <div class="map-placeholder">
    {h["media"]("winter", "hero-summer", "", seed=33, sizes="(min-width:960px) 50vw, 100vw")}
    <div class="inner">
      {h["icon"]("pin")}
      <p style="font-family:var(--font-display);font-size:1.8rem;line-height:1.1">Поляниця,<br>вулиця Стаїще, 489</p>
      <div class="hero__actions" style="margin:0;justify-content:center">
        <button class="btn" type="button" data-map-load>Показати карту</button>
        <a class="btn btn--light" href="{MAPS_LINK}" target="_blank" rel="noopener">Маршрут ↗</a>
      </div>
    </div>
  </div>
</div>'''
