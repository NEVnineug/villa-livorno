# -*- coding: utf-8 -*-
"""Content of the Villa LIVORNO site.

Facts are taken from the hotel's existing website (villa-livorno.com: home,
rooms, gallery, booking, contacts). Do not add numbers or claims that the
hotel has not confirmed.
"""
from urllib.parse import quote

SITE_URL = "https://villa-livorno.com/"

PHONE_BOOK = "+38 (097) 489-20-20"       # відділ бронювання
PHONE_BOOK_TEL = "+380974892020"
PHONE_MSG = "+38 (050) 489-20-20"        # рецепція, Viber, WhatsApp
PHONE_MSG_TEL = "+380504892020"
EMAIL = "villalivorno2020@gmail.com"
ADDRESS_HTML = "вулиця Стаїще, 489<br>с. Поляниця, Івано-Франківська обл.<br>78593, Україна"
ADDRESS_LINE = "вулиця Стаїще, 489, Поляниця, Івано-Франківська область, 78593"
MAPS_QUERY = "Villa Livorno, вулиця Стаїще 489, Поляниця"
MAPS_LINK = "https://www.google.com/maps/search/?api=1&query=" + quote(MAPS_QUERY)
MAP_EMBED = "https://www.google.com/maps?q=" + quote(MAPS_QUERY) + "&output=embed&hl=uk"

# Room categories as listed on villa-livorno.com/rooms
ROOMS = [
    dict(id="standard-family", name="Стандарт сімейний", cat="Стандарт", area=24, guests=3,
         scene="roomday", photo="room-standard-family.jpg",
         lead="Найкомпактніша категорія вілли: затишний номер для пари або невеликої родини.",
         fit="Пара · родина з дитиною"),
    dict(id="standard-triple", name="Стандарт тримісний", cat="Стандарт", area=32, guests=3,
         scene="room", photo="room-standard-triple.jpg",
         lead="Просторий тримісний номер — зручно для компанії друзів чи родини з підлітком.",
         fit="Друзі · родина"),
    dict(id="family-superior", name="Сімейний тримісний покращений", cat="Сімейний", area=32, guests=3,
         scene="roomwin", photo="room-family-superior.jpg",
         lead="Покращений сімейний номер для спокійного відпочинку всією родиною.",
         fit="Родина"),
    dict(id="junior-attic", name="Напівлюкс у мансарді", cat="Напівлюкс", area=32, guests=3,
         scene="roomday", photo="room-junior-attic.jpg",
         lead="Номер під дахом вілли — для тих, хто любить особливу атмосферу мансарди.",
         fit="Пара · родина"),
    dict(id="suite", name="Люкс", cat="Люкс", area=45, guests=3,
         scene="room", photo="room-suite.jpg",
         lead="Одна з найпросторіших категорій вілли — 45 м² для неспішного відпочинку.",
         fit="Пара · родина"),
    dict(id="suite-superior", name="Люкс покращений", cat="Люкс", area=45, guests=3,
         scene="roomwin", photo="room-suite-superior.jpg",
         lead="Покращений люкс площею 45 м² — найвища категорія розміщення у Villa LIVORNO.",
         fit="Пара · родина"),
]

FAQ_MAIN = [
    ("Як далеко від вілли до Буковеля?",
     "Villa LIVORNO розташована в Поляниці, за 1,7 км від гірськолижного курорту «Буковель». "
     "<a href=\"contacts.html\">Як дістатися →</a>"),
    ("Коли працює басейн і яка температура води?",
     "Відкритий басейн з теплою водою працює щодня з 10:00 до 22:00, температура води — 28–30°. Басейн працює за будь-якої погоди."),
    ("Чи є парковка?",
     "Так, для гостей є безкоштовна парковка: 15 відкритих і 11 критих паркомісць."),
    ("Де сушити лижі та спорядження?",
     "У віллі є окреме приміщення для сушіння лиж і спорядження."),
    ("Скільки гостей вміщує вілла?",
     "Номерний фонд розрахований приблизно на 90 гостей — можна приїхати великою родиною чи компанією. "
     "Для груп підберемо кілька номерів: <a href=\"booking.html?topic=Група\">надіслати запит</a>."),
    ("Як забронювати номер?",
     "Залиште заявку на сайті, зателефонуйте у відділ бронювання "
     "<a href=\"tel:" + PHONE_BOOK_TEL + "\">" + PHONE_BOOK + "</a> або напишіть у Viber / WhatsApp "
     "<a href=\"tel:" + PHONE_MSG_TEL + "\">" + PHONE_MSG + "</a>. Менеджер підтвердить наявність, вартість та умови бронювання."),
]

HOTEL_LD = {
    "@context": "https://schema.org",
    "@type": "Hotel",
    "name": "Villa LIVORNO",
    "alternateName": "Вілла Ліворно",
    "url": SITE_URL,
    "telephone": PHONE_BOOK_TEL,
    "email": EMAIL,
    "image": SITE_URL + "assets/img/og.jpg",
    "description": "Готель у Поляниці за 1,7 км від курорту «Буковель»: номери з видом на гори, відкритий басейн з теплою водою, баня на дровах, чан і ресторан.",
    "address": {"@type": "PostalAddress", "streetAddress": "вулиця Стаїще, 489", "addressLocality": "Поляниця",
                "addressRegion": "Івано-Франківська область", "postalCode": "78593", "addressCountry": "UA"},
    "amenityFeature": [
        {"@type": "LocationFeatureSpecification", "name": "Відкритий басейн з підігрівом", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Баня на дровах", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Чан-джакузі", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Ресторан", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Безкоштовна парковка", "value": True},
        {"@type": "LocationFeatureSpecification", "name": "Сушарка для лиж", "value": True},
    ],
}


def room_card(h, r, i):
    ic = h["icon"]
    return f'''
<article class="room-card reveal" style="--d:{(i % 3) * .08:.2f}s">
  {h["media"](r["scene"], r["photo"], "Номер «" + r["name"] + "» у Villa LIVORNO", seed=10 + i)}
  <div class="room-card__body">
    <div class="room-card__top"><span class="room-card__cat">{r["cat"]}</span><span class="muted" style="font-size:.82rem">{r["fit"]}</span></div>
    <h3>{r["name"]}</h3>
    <ul class="specs">
      <li>{ic("area")}{r["area"]} м²</li>
      <li>{ic("guests")}до {r["guests"]} гостей</li>
    </ul>
    <div class="room-card__actions">
      <a class="link-arrow" href="rooms.html#{r["id"]}">Детальніше</a>
      <a class="btn btn--sm" href="booking.html?room={quote(r["name"])}">Дізнатися ціну</a>
    </div>
  </div>
</article>'''


# ====================================================================== pages
def pages(h):
    M, ic, A = h["media"], h["icon"], h["ARROW"]
    out = []

    # ------------------------------------------------------------- HOME
    rooms_rail = "".join(room_card(h, r, i) for i, r in enumerate(ROOMS))
    home = f'''
<section class="hero" aria-labelledby="hero-title">
  {M("dusk", "hero.jpg", "Villa LIVORNO у Поляниці на тлі Карпатських гір", seed=7, eager=True)}
  <div class="container hero__inner">
    <p class="hero__kicker reveal-hero" style="--d:.05s">Поляниця · Буковель · Карпати</p>
    <h1 id="hero-title" class="reveal-hero" style="--d:.15s">Карпатська <em>вілла</em> за 1,7&nbsp;км від Буковеля</h1>
    <p class="hero__sub reveal-hero" style="--d:.3s">Номери з видом на гори та ліс, відкритий басейн з теплою водою, баня на дровах, чан і власний ресторан — усе для відпочинку взимку та влітку.</p>
    <div class="hero__actions reveal-hero" style="--d:.45s">
      <a class="btn" href="booking.html">Перевірити дати {A}</a>
      <a class="btn btn--light" href="rooms.html">Переглянути номери</a>
    </div>
  </div>
  <div class="hero__facts">
    <div class="container">
      <ul class="facts">
        <li><strong>1,7 км</strong><span>до курорту «Буковель»</span></li>
        <li><strong>28–30°</strong><span>вода в басейні, щодня 10:00–22:00</span></li>
        <li><strong>≈90</strong><span>гостей одночасно — для родин і компаній</span></li>
        <li><strong>26</strong><span>безкоштовних паркомісць, з них 11 критих</span></li>
      </ul>
    </div>
  </div>
</section>

<div class="hero-booking"><div class="container">{h["quickbook"]()}</div></div>

<section class="section" aria-labelledby="about-title">
  <div class="container split">
    <div class="intro-media reveal">
      {M("evening", "villa-exterior.jpg", "Фасад Villa LIVORNO ввечері", cls="media--arch", seed=21)}
      {M("morning", "villa-view.jpg", "Вид на гори та ліс з території вілли", cls="media--round", seed=22)}
      <div class="intro-badge" aria-hidden="true"><div><strong>1,7</strong><span>км до<br>Буковеля</span></div></div>
    </div>
    <div class="prose reveal" style="--d:.1s">
      <span class="eyebrow">Про віллу</span>
      <h2 id="about-title">Тиша Поляниці — і схили Буковеля поруч</h2>
      <p class="lead">Villa LIVORNO — готель у Поляниці, у серці Карпат. Комфортабельні номери з видом на гори та ліси, а планування вілли дозволяє прийняти близько 90 гостей одночасно.</p>
      <ul class="checklist">
        <li>{ic("check")}<span><b>Близько до схилів</b> — 1,7 км до гірськолижного курорту «Буковель».</span></li>
        <li>{ic("check")}<span><b>Відкритий басейн з теплою водою</b> — 28–30°, працює за будь-якої погоди.</span></li>
        <li>{ic("check")}<span><b>Баня на дровах і чан-джакузі</b> — для відновлення після активного дня.</span></li>
        <li>{ic("check")}<span><b>Ресторан</b> української та європейської кухні просто у віллі.</span></li>
      </ul>
      <div class="row-between mt-3" style="justify-content:flex-start">
        <a class="btn btn--ghost" href="leisure.html">Що є у віллі {A}</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--sand" aria-labelledby="rooms-title" data-rail>
  <div class="container">
    <div class="row-between" style="margin-bottom:var(--space-5)">
      <div class="section-head reveal" style="margin:0">
        <span class="eyebrow">Номери</span>
        <h2 id="rooms-title">Шість категорій — від затишного стандарту до просторого люксу</h2>
      </div>
      <div class="rail-controls reveal">
        <button class="rail-btn" type="button" data-prev aria-label="Попередні номери">{ic("chev-l")}</button>
        <button class="rail-btn" type="button" data-next aria-label="Наступні номери">{ic("chev-r")}</button>
      </div>
    </div>
    <div class="rooms-rail" tabindex="0" aria-label="Категорії номерів">{rooms_rail}</div>
    <div class="row-between mt-4">
      <p class="muted" style="max-width:56ch">Вартість залежить від дат і кількості гостей — надішліть запит, і менеджер назве ціну на ваші дати.</p>
      <a class="link-arrow" href="rooms.html">Порівняти всі номери {ic("arrow")}</a>
    </div>
  </div>
</section>

<section class="feature" aria-labelledby="pool-title">
  {M("pool", "pool.jpg", "Відкритий басейн з підігрівом у Villa LIVORNO", seed=41)}
  <div class="container feature__inner">
    <span class="eyebrow reveal">Басейн</span>
    <h2 id="pool-title" class="reveal">Тепла вода просто неба — навіть коли довкола сніг</h2>
    <p class="lead reveal">Відкритий басейн з підігрівом працює за будь-якої погоди: плавайте з видом на Карпати після катання на лижах чи прогулянки горами.</p>
    <ul class="metrics reveal">
      <li><strong>28–30°</strong><span>температура води</span></li>
      <li><strong>10–22</strong><span>щодня, години роботи</span></li>
    </ul>
    <div class="reveal"><a class="btn btn--light" href="leisure.html#pool">Детальніше про басейн {A}</a></div>
  </div>
</section>

<section class="section" aria-labelledby="exp-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div><span class="eyebrow">Відпочинок у віллі</span><h2 id="exp-title" class="mt-2">Тепло, пара і смачна вечеря — без виїзду з території</h2></div>
      <p class="lead">Після схилів чи гірських маршрутів усе потрібне для відновлення — тут же, у Villa LIVORNO.</p>
    </div>
    <div class="exp-grid">
      <a class="exp reveal" href="leisure.html#banya">
        {M("sauna", "banya.jpg", "Баня на дровах у Villa LIVORNO", seed=51)}
        <div class="exp__head"><span class="exp__num">01</span><h3>Баня на дровах</h3></div>
        <p>Справжній жар від дров — найкращий спосіб зігрітися після катання чи довгої прогулянки.</p>
      </a>
      <a class="exp reveal" style="--d:.1s" href="leisure.html#chan">
        {M("chan", "chan.jpg", "Чан-джакузі під відкритим небом", seed=52)}
        <div class="exp__head"><span class="exp__num">02</span><h3>Чан-джакузі</h3></div>
        <p>Гаряча вода, гірське повітря і зоряне небо над головою.</p>
      </a>
      <a class="exp reveal" href="leisure.html#restaurant">
        {M("table", "restaurant.jpg", "Ресторан Villa LIVORNO", seed=53)}
        <div class="exp__head"><span class="exp__num">03</span><h3>Ресторан</h3></div>
        <p>Страви української та європейської кухонь — смачно поїсти, не виїжджаючи з території.</p>
      </a>
      <a class="exp reveal" style="--d:.1s" href="leisure.html#events">
        {M("evening", "events.jpg", "Святкова подія у Villa LIVORNO", seed=54)}
        <div class="exp__head"><span class="exp__num">04</span><h3>Свята та події</h3></div>
        <p>День народження, сімейне свято чи відпочинок компанією — розкажіть про подію, і ми запропонуємо формат.</p>
      </a>
    </div>
  </div>
</section>

<section class="section section--dark" aria-labelledby="perks-title">
  <div class="container">
    <div class="section-head section-head--split reveal">
      <div><span class="eyebrow">Зручно з першого дня</span><h2 id="perks-title" class="mt-2">Продумано для лижників, родин і компаній</h2></div>
      <p class="lead">Практичні дрібниці, які роблять відпочинок у горах легким.</p>
    </div>
    <div class="perks">
      <div class="perk reveal">{ic("ski")}<h3>1,7 км до Буковеля</h3><p>Швидко до підйомників — і тиша гірського села ввечері.</p></div>
      <div class="perk reveal" style="--d:.08s">{ic("drying")}<h3>Сушарка для лиж</h3><p>Окреме приміщення для сушіння лиж і спорядження.</p></div>
      <div class="perk reveal" style="--d:.16s">{ic("parking")}<h3>Безкоштовний паркінг</h3><p>15 відкритих і 11 критих паркомісць для гостей вілли.</p></div>
      <div class="perk reveal" style="--d:.24s">{ic("guests")}<h3>До 90 гостей</h3><p>Місце для великої родини, корпоративу чи групи друзів.</p></div>
    </div>
  </div>
</section>

<section class="section section--sand" id="booking" aria-labelledby="lead-title">
  <div class="container lead-block">
    <div class="reveal">
      <span class="eyebrow">Бронювання</span>
      <h2 id="lead-title" class="mt-2">Забронюйте напряму — швидко і без посередників</h2>
      <p class="lead mt-3">Залиште заявку, і менеджер відділу бронювання зв'яжеться з вами, щоб підтвердити наявність номерів і вартість.</p>
      <ol class="steps mt-5">
        <li><div><h4>Заявка</h4><p>Вкажіть дати, кількість гостей і бажаний номер — або залиште вибір нам.</p></div></li>
        <li><div><h4>Підтвердження</h4><p>Менеджер перевірить наявність і назве вартість та умови бронювання.</p></div></li>
        <li><div><h4>Відпочинок</h4><p>Приїжджайте до Поляниці — ми чекаємо на вас.</p></div></li>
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
        <li><span class="ic">{ic("viber")}</span><div><small>Рецепція · Viber · WhatsApp</small><a href="tel:{PHONE_MSG_TEL}">{PHONE_MSG}</a></div></li>
        <li><span class="ic">{ic("mail")}</span><div><small>E-mail</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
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
    out.append(dict(slug="index", title="Villa LIVORNO — готель у Поляниці за 1,7 км від Буковеля",
                    desc="Вілла в Карпатах за 1,7 км від Буковеля: номери з видом на гори, відкритий басейн з теплою водою 28–30°, баня на дровах, чан і ресторан. Бронюйте напряму.",
                    body=home, active="", jsonld=[HOTEL_LD]))

    # ------------------------------------------------------------- ROOMS
    rows = []
    for i, r in enumerate(ROOMS):
        rows.append(f'''
<article class="room-row" id="{r["id"]}">
  <div class="room-row__media reveal">
    {M(r["scene"], r["photo"], "Номер «" + r["name"] + "»", seed=60 + i * 3, cls="")}
    {M("morning" if i % 2 else "winter", r["photo"].replace(".jpg", "-2.jpg"), "Вид з вікна номера «" + r["name"] + "»", seed=61 + i * 3)}
    {M("roomday" if i % 2 else "room", r["photo"].replace(".jpg", "-3.jpg"), "Інтер'єр номера «" + r["name"] + "»", seed=62 + i * 3)}
  </div>
  <div class="reveal" style="--d:.1s">
    <span class="room-row__index">0{i + 1} / 0{len(ROOMS)} · {r["cat"]}</span>
    <h2>{r["name"]}</h2>
    <dl class="room-row__specs">
      <div><dt>Площа</dt><dd>{r["area"]}<span class="u">м²</span></dd></div>
      <div><dt>Гостей</dt><dd>до {r["guests"]}</dd></div>
      <div><dt>Кому</dt><dd style="font-size:1.1rem;font-family:var(--font-body);font-weight:600;line-height:1.5">{r["fit"]}</dd></div>
    </dl>
    <p class="lead">{r["lead"]}</p>
    <div class="room-row__actions">
      <a class="btn" href="booking.html?room={quote(r["name"])}">Дізнатися ціну на мої дати {A}</a>
      <a class="btn btn--ghost" href="tel:{PHONE_BOOK_TEL}">{ic("phone")} Подзвонити</a>
    </div>
  </div>
</article>''')
    table_rows = "".join(
        f'<tr><th scope="row">{r["name"]}</th><td>{r["cat"]}</td><td>{r["area"]} м²</td><td>до {r["guests"]}</td>'
        f'<td><a class="link-arrow" href="booking.html?room={quote(r["name"])}">Запит</a></td></tr>' for r in ROOMS)
    rooms_body = f'''
{h["page_hero"]("Номери з видом на гори та ліс", "Шість категорій — від затишного «Стандарту» на 24 м² до «Люксу» площею 45 м². Оберіть свій або дозвольте нам підібрати номер під вашу компанію.", ["Номери"], scene="roomwin", photo="rooms-hero.jpg", seed=5, eyebrow="6 категорій")}
<div class="hero-booking"><div class="container">{h["quickbook"]()}</div></div>

<section class="section" aria-label="Категорії номерів">
  <div class="container">{"".join(rows)}</div>
</section>

<section class="section section--sand" aria-labelledby="cmp-title">
  <div class="container">
    <div class="section-head reveal"><span class="eyebrow">Порівняння</span><h2 id="cmp-title">Усі категорії на одному екрані</h2>
      <p class="lead">Плануєте поїздку великою компанією? Вілла вміщує близько 90 гостей — ми підберемо кілька номерів поруч.</p></div>
    <div class="table-wrap reveal">
      <table class="compare">
        <caption class="visually-hidden">Порівняння категорій номерів Villa LIVORNO</caption>
        <thead><tr><th scope="col">Номер</th><th scope="col">Категорія</th><th scope="col">Площа</th><th scope="col">Гостей</th><th scope="col"><span class="visually-hidden">Дія</span></th></tr></thead>
        <tbody>{table_rows}</tbody>
      </table>
    </div>
    <p class="notice mt-3">Вартість проживання залежить від дат, тривалості та кількості гостей. Актуальну ціну назве менеджер відділу бронювання.</p>
  </div>
</section>
{h["cta_band"]("Не впевнені, який номер обрати?", "Розкажіть, скільки вас і на які дати плануєте поїздку — менеджер підбере оптимальний варіант.")}
'''
    out.append(dict(slug="rooms", title="Номери готелю Villa LIVORNO — Поляниця, Буковель",
                    desc="Номери Villa LIVORNO: Стандарт, Сімейний покращений, Напівлюкс у мансарді, Люкс і Люкс покращений — від 24 до 45 м², з видом на гори та ліс. Дізнайтеся ціну на свої дати.",
                    body=rooms_body, active="rooms.html"))

    # ------------------------------------------------------------- LEISURE
    leisure_body = f'''
{h["page_hero"]("Басейн, баня, чан і ресторан", "Усе для відпочинку та відновлення — на території вілли, за 1,7 км від Буковеля.", ["Відпочинок"], scene="pool", photo="leisure-hero.jpg", seed=8, eyebrow="Відпочинок у Villa LIVORNO")}
<nav class="subnav" aria-label="Розділи сторінки"><div class="container"><ul>
  <li><a href="#pool">Басейн</a></li><li><a href="#banya">Баня на дровах</a></li><li><a href="#chan">Чан-джакузі</a></li>
  <li><a href="#restaurant">Ресторан</a></li><li><a href="#events">Свята та події</a></li><li><a href="#ski">Лижникам і авто</a></li>
</ul></div></nav>

<section class="section">
  <div class="container info-blocks">
    <article class="info-row" id="pool">
      <div class="info-row__media reveal">{M("pool", "pool-2.jpg", "Відкритий басейн з підігрівом", seed=71)}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">01 · Басейн</span>
        <h2>Відкритий басейн з теплою водою</h2>
        <div class="prose"><p class="lead">Басейн під відкритим небом працює за будь-якої погоди — і в зимовий вечір, і влітку. Тепла вода та гірські краєвиди навколо.</p></div>
        <ul class="kv"><li><b>28–30°</b><span>Температура води</span></li><li><b>10:00–22:00</b><span>Щодня</span></li><li><b>Будь-яка</b><span>погода</span></li></ul>
      </div>
    </article>

    <article class="info-row" id="banya">
      <div class="info-row__media reveal">{M("sauna", "banya-2.jpg", "Баня на дровах", cls="media--arch", seed=72)}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">02 · Баня</span>
        <h2>Баня на дровах</h2>
        <div class="prose"><p class="lead">Традиційний жар від дров — щоб зігрітися і розслабитися після дня на схилах.</p>
        <p>Час відвідування та умови уточнюйте на рецепції або у відділі бронювання.</p></div>
        <div class="mt-4"><a class="btn btn--ghost" href="booking.html?topic=Баня%20на%20дровах#booking-form">Запитати про баню {A}</a></div>
      </div>
    </article>

    <article class="info-row" id="chan">
      <div class="info-row__media reveal">{M("chan", "chan-2.jpg", "Чан-джакузі під відкритим небом", seed=73)}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">03 · Чан</span>
        <h2>Чан-джакузі</h2>
        <div class="prose"><p class="lead">Гаряча вода просто неба, свіже гірське повітря та зорі над головою — ідеальне завершення карпатського дня.</p>
        <p>Час відвідування та умови уточнюйте на рецепції або у відділі бронювання.</p></div>
        <div class="mt-4"><a class="btn btn--ghost" href="booking.html?topic=Чан-джакузі#booking-form">Запитати про чан {A}</a></div>
      </div>
    </article>

    <article class="info-row" id="restaurant">
      <div class="info-row__media reveal">{M("table", "restaurant-2.jpg", "Зала ресторану Villa LIVORNO", seed=74)}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">04 · Ресторан</span>
        <h2>Українська та європейська кухня</h2>
        <div class="prose"><p class="lead">Власний ресторан вілли — щоб смачно поїсти, не виїжджаючи з території. Знайомі страви української кухні та європейська класика.</p></div>
        <div class="mt-4"><a class="btn btn--ghost" href="tel:{PHONE_MSG_TEL}">{ic("phone")} Зв'язатися з рецепцією</a></div>
      </div>
    </article>

    <article class="info-row" id="events">
      <div class="info-row__media reveal">{M("evening", "events-2.jpg", "Святковий вечір у Villa LIVORNO", cls="media--arch", seed=75)}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">05 · Події</span>
        <h2>Свята, групи та корпоративи</h2>
        <div class="prose"><p class="lead">Вілла приймає близько 90 гостей одночасно, а ресторан — поруч. Плануєте сімейне свято, відпочинок великою компанією чи корпоратив? Розкажіть про подію — запропонуємо розміщення та формат.</p></div>
        <div class="mt-4"><a class="btn" href="booking.html?topic=Свято%20або%20група#booking-form">Надіслати запит на подію {A}</a></div>
      </div>
    </article>

    <article class="info-row" id="ski">
      <div class="info-row__media reveal">{M("winter", "winter.jpg", "Villa LIVORNO взимку", seed=76)}</div>
      <div class="reveal" style="--d:.1s">
        <span class="eyebrow">06 · Практично</span>
        <h2>Лижникам і тим, хто за кермом</h2>
        <ul class="checklist mt-3">
          <li>{ic("ski")}<span><b>1,7 км</b> до гірськолижного курорту «Буковель».</span></li>
          <li>{ic("drying")}<span><b>Приміщення для сушіння</b> лиж і спорядження.</span></li>
          <li>{ic("parking")}<span><b>Безкоштовна парковка:</b> 15 відкритих і 11 критих місць.</span></li>
        </ul>
      </div>
    </article>
  </div>
</section>
{h["cta_band"]()}
'''
    out.append(dict(slug="leisure", title="Басейн, баня на дровах, чан і ресторан — Villa LIVORNO, Буковель",
                    desc="Відкритий басейн з теплою водою 28–30° (щодня 10:00–22:00), баня на дровах, чан-джакузі, ресторан української та європейської кухні. Villa LIVORNO, Поляниця.",
                    body=leisure_body, active="leisure.html"))

    # ------------------------------------------------------------- GALLERY
    G = [
        ("rooms", "Номери", "room", "gallery-room-1.jpg", "4 / 5"), ("pool", "Басейн", "pool", "gallery-pool-1.jpg", "4 / 3"),
        ("territory", "Територія", "evening", "gallery-territory-1.jpg", "4 / 3"), ("spa", "Баня і чан", "chan", "gallery-chan-1.jpg", "1 / 1"),
        ("restaurant", "Ресторан", "table", "gallery-restaurant-1.jpg", "4 / 5"), ("rooms", "Номери", "roomday", "gallery-room-2.jpg", "4 / 3"),
        ("territory", "Територія", "winter", "gallery-territory-2.jpg", "4 / 5"), ("pool", "Басейн", "pool", "gallery-pool-2.jpg", "1 / 1"),
        ("spa", "Баня і чан", "sauna", "gallery-banya-1.jpg", "4 / 3"), ("rooms", "Номери", "roomwin", "gallery-room-3.jpg", "1 / 1"),
        ("territory", "Територія", "morning", "gallery-territory-3.jpg", "4 / 3"), ("restaurant", "Ресторан", "table", "gallery-restaurant-2.jpg", "4 / 3"),
        ("rooms", "Номери", "room", "gallery-room-4.jpg", "4 / 3"), ("territory", "Територія", "forest", "gallery-territory-4.jpg", "4 / 5"),
        ("spa", "Баня і чан", "sauna", "gallery-banya-2.jpg", "4 / 5"), ("pool", "Басейн", "pool", "gallery-pool-3.jpg", "4 / 3"),
        ("rooms", "Номери", "roomday", "gallery-room-5.jpg", "4 / 5"), ("territory", "Територія", "dusk", "gallery-territory-5.jpg", "4 / 3"),
    ]
    cats = [("all", "Усі"), ("rooms", "Номери"), ("pool", "Басейн"), ("spa", "Баня і чан"), ("restaurant", "Ресторан"), ("territory", "Територія")]
    filt = "".join(f'<button class="filter-btn" type="button" data-filter="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in cats)
    items = "".join(
        f'<button class="g-item reveal" type="button" data-cat="{cat}" data-caption="{label}" aria-label="Відкрити фото: {label}">'
        f'{M(scene, photo, "Villa LIVORNO — " + label.lower(), tag=label, seed=80 + i, style="--ar:" + ar)}</button>'
        for i, (cat, label, scene, photo, ar) in enumerate(G))
    gallery_body = f'''
{h["page_hero"]("Галерея", "Номери, басейн, баня і чан, ресторан та карпатські краєвиди навколо вілли.", ["Галерея"], scene="morning", photo="gallery-hero.jpg", seed=9, eyebrow="Villa LIVORNO у фото")}
<section class="section">
  <div class="container">
    <div class="filters" role="group" aria-label="Фільтр галереї">{filt}</div>
    <div class="gallery">{items}</div>
  </div>
</section>
<dialog class="lightbox" aria-label="Перегляд фото">
  <div class="lightbox__inner">
    <div class="lightbox__stage"></div>
    <button class="lb-close" type="button" aria-label="Закрити">{ic("close")}</button>
    <button class="lb-prev" type="button" aria-label="Попереднє фото">{ic("chev-l")}</button>
    <button class="lb-next" type="button" aria-label="Наступне фото">{ic("chev-r")}</button>
    <p class="lb-caption"></p>
  </div>
</dialog>
{h["cta_band"]("Хочете побачити все наживо?", "Оберіть дати — і ми підберемо номер з видом на гори.")}
'''
    out.append(dict(slug="gallery", title="Галерея: фото номерів, басейну та території — Villa LIVORNO",
                    desc="Фото Villa LIVORNO у Поляниці: номери, відкритий басейн з підігрівом, баня на дровах і чан, ресторан, територія вілли взимку та влітку.",
                    body=gallery_body, active="gallery.html"))

    # ------------------------------------------------------------- BOOKING
    booking_body = f'''
{h["page_hero"]("Бронювання", "Надішліть заявку — менеджер перевірить наявність номерів на ваші дати та назве вартість.", ["Бронювання"], scene="evening", photo="booking-hero.jpg", seed=12, eyebrow="Бронювання напряму")}
<section class="section section--sand">
  <div class="container lead-block lead-block--form-first">
    <div class="reveal" style="--d:.1s">{h["lead_form"]("booking-form", "Заявка на бронювання", "Поля з * обов'язкові. Заявка ні до чого не зобов'язує — ціну та умови ви дізнаєтесь до оплати.", cta="Надіслати заявку")}</div>
    <div class="reveal">
      <span class="eyebrow">Як це працює</span>
      <h2 class="mt-2" style="font-size:clamp(2rem,1.5rem + 1.6vw,2.8rem)">Три кроки до відпочинку в Карпатах</h2>
      <ol class="steps mt-4">
        <li><div><h4>Заявка</h4><p>Дати, кількість гостей, бажаний номер. Не знаєте, що обрати? Залиште поле «Номер» порожнім.</p></div></li>
        <li><div><h4>Підтвердження</h4><p>Менеджер відділу бронювання зв'яжеться зручним для вас способом, підтвердить наявність, вартість та умови.</p></div></li>
        <li><div><h4>Приїзд</h4><p>Вулиця Стаїще, 489, Поляниця — за 1,7 км від Буковеля. Безкоштовна парковка на території.</p></div></li>
      </ol>
      <h3 class="mt-5" style="font-size:1.6rem">Зручніше голосом?</h3>
      <ul class="contact-list mt-3">
        <li><span class="ic">{ic("phone")}</span><div><small>Відділ бронювання</small><a href="tel:{PHONE_BOOK_TEL}">{PHONE_BOOK}</a></div></li>
        <li><span class="ic">{ic("viber")}</span><div><small>Рецепція · Viber · WhatsApp</small><a href="tel:{PHONE_MSG_TEL}">{PHONE_MSG}</a></div></li>
        <li><span class="ic">{ic("mail")}</span><div><small>E-mail</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
      </ul>
      <div class="messengers mt-3">{h["messengers"](tel=False)}</div>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="rules-title" id="rules">
  <div class="container split" style="align-items:start">
    <div class="reveal">
      <span class="eyebrow">Правила</span>
      <h2 id="rules-title" class="mt-2">Правила бронювання і поселення в готель</h2>
      <p class="lead mt-3">Час заїзду та виїзду, умови передоплати і скасування залежать від дат і категорії номера. Менеджер надішле їх разом із підтвердженням бронювання — до будь-якої оплати.</p>
    </div>
    <div class="reveal" style="--d:.1s">
      {h["faq"]([
          ("Як підтверджується бронювання?", "Після заявки менеджер відділу бронювання зв'язується з вами, перевіряє наявність номерів і повідомляє вартість та умови бронювання."),
          ("Чи можна забронювати телефоном?", "Так: відділ бронювання — <a href=\"tel:" + PHONE_BOOK_TEL + "\">" + PHONE_BOOK + "</a>, рецепція та Viber / WhatsApp — <a href=\"tel:" + PHONE_MSG_TEL + "\">" + PHONE_MSG + "</a>."),
          ("Ми їдемо великою компанією. Це можливо?", "Так. Вілла вміщує близько 90 гостей. Вкажіть кількість людей у заявці — ми запропонуємо кілька номерів."),
          ("Чи є парковка для гостей?", "Так, безкоштовна: 15 відкритих і 11 критих паркомісць."),
      ])}
    </div>
  </div>
</section>
'''
    out.append(dict(slug="booking", title="Бронювання готелю Villa LIVORNO — Поляниця, Буковель",
                    desc="Забронюйте номер у Villa LIVORNO напряму: заявка онлайн, телефон відділу бронювання +38 (097) 489-20-20, Viber / WhatsApp +38 (050) 489-20-20. Правила бронювання і поселення.",
                    body=booking_body, active="booking.html"))

    # ------------------------------------------------------------- CONTACTS
    contacts_body = f'''
{h["page_hero"]("Як нас знайти", "Villa LIVORNO — село Поляниця, вулиця Стаїще, 489. За 1,7 км від гірськолижного курорту «Буковель».", ["Контакти"], scene="forest", photo="contacts-hero.jpg", seed=14, eyebrow="Контакти")}
<section class="section">
  <div class="container location">
    <div class="reveal">
      <span class="eyebrow">Зв'язатися з нами</span>
      <h2 class="mt-2" style="font-size:clamp(2rem,1.5rem + 1.6vw,2.8rem)">Відповімо на запитання та допоможемо з бронюванням</h2>
      <ul class="contact-list mt-4">
        <li><span class="ic">{ic("phone")}</span><div><small>Відділ бронювання</small><a href="tel:{PHONE_BOOK_TEL}">{PHONE_BOOK}</a></div></li>
        <li><span class="ic">{ic("viber")}</span><div><small>Рецепція · Viber · WhatsApp</small><a href="tel:{PHONE_MSG_TEL}">{PHONE_MSG}</a></div></li>
        <li><span class="ic">{ic("mail")}</span><div><small>E-mail</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><span class="ic">{ic("pin")}</span><div><small>Адреса</small><b>{ADDRESS_LINE}</b><div class="sub">1,7 км до курорту «Буковель»</div></div></li>
        <li><span class="ic">{ic("parking")}</span><div><small>Паркування</small><b>Безкоштовно</b><div class="sub">15 відкритих і 11 критих місць</div></div></li>
      </ul>
      <div class="messengers mt-4">{h["messengers"](mail=False)}</div>
      <div class="ext-links mt-3"><a class="btn btn--ghost btn--sm" href="{MAPS_LINK}" target="_blank" rel="noopener">{ic("route")} Прокласти маршрут у Google Maps</a></div>
    </div>
    {map_block(h, tall=True)}
  </div>
</section>
<section class="section section--sand" aria-labelledby="c-form">
  <div class="container lead-block">
    <div class="reveal">
      <span class="eyebrow">Швидкий запит</span>
      <h2 id="c-form" class="mt-2">Залиште номер — ми передзвонимо</h2>
      <p class="lead mt-3">Підкажемо щодо номерів, дат і відпочинку у віллі.</p>
    </div>
    <div class="reveal" style="--d:.1s">{h["lead_form"]("contact-form", "Зворотний дзвінок", "Вкажіть ім'я та телефон — менеджер зв'яжеться з вами.", topic="Зворотний дзвінок", with_dates=False, cta="Чекаю на дзвінок")}</div>
  </div>
</section>
'''
    out.append(dict(slug="contacts", title="Контакти Villa LIVORNO — Поляниця, вулиця Стаїще, 489",
                    desc="Контакти Villa LIVORNO: вулиця Стаїще 489, Поляниця, Івано-Франківська обл. Бронювання +38 (097) 489-20-20, рецепція / Viber / WhatsApp +38 (050) 489-20-20, villalivorno2020@gmail.com.",
                    body=contacts_body, active="contacts.html", jsonld=[HOTEL_LD]))

    # ------------------------------------------------------------- 404
    nf = f'''
<section class="notfound">
  {M("evening", None, "", seed=99)}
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
    {h["media"]("winter", None, "", seed=33)}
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
