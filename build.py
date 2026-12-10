# -*- coding: utf-8 -*-
"""Сборка сайта Valora — маркетингового агентства: общий каркас + содержимое страниц → *.html рядом.

Шапка, подвал и реквизиты живут здесь в одном месте, поэтому контакт
меняется одной правкой в SITE, а не в девяти файлах.

    PYTHONIOENCODING=utf-8 python build.py

Сайт продаёт «обёртку»: посадочная страница, лид-магнит и чат-бот (с 11.12.2026
снова; 16.11–11.12 здесь было агентство с рекламой, видео и т. д. — оно ушло в
историю git). Исполнитель — ИП на НПД. Деньги и условия берутся из договора
(Valora/dogovor/build_dogovor.py: п. 3.1, 6.2, Приложение № 1): сначала договор,
потом сайт.
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

SITE = {
    # Адрес сайта без слэша в конце — для og:url и og:image.
    "base": "https://valora-studio.github.io",
    "org": "ИП Андрюшин Андрей Вячеславович",
    "org_dat": "индивидуальному предпринимателю Андрюшину Андрею Вячеславовичу",
    "inn": "222112243596",          # ИНН ИП совпадает с личным ИНН
    "ogrnip": "326220200125931",    # из выписки ЕГРИП, ИП с 19.10.2026; пусто — ОГРНИП нигде не выводится
    "city": "г. Барнаул, Алтайский край",
    # Почту на сайте не указываем — связь через Telegram и телефон.
    "phone": "+7 983 601-89-54",
    "tg": "yamizxcq",     # username без @
}
# ПРЕДПОЛОЖЕНИЕ: ИП применяет НПД (как раньше самозанятый). От этого зависят
# строки про НДС и чек «Мой налог» — они собраны в TAX. Режим другой — править здесь.
TAX = {
    "status": "применяет налог на профессиональный доход (Федеральный закон № 422-ФЗ)",
    "vat_short": "НДС не облагается: исполнитель применяет налог на профессиональный доход.",
    "vat_oferta": "НДС не облагается (ч. 9 ст. 2 Федерального закона от 27.11.2018 № 422-ФЗ).",
    "receipt": "формирует чек в приложении «Мой налог»",
}
EDITION = "11.12.2026"

NAV = [
    ("index", "Главная"),
    ("services", "Услуги и цены"),
    ("how", "Как работаем"),
    ("works", "Работы"),
    ("contact", "Контакты"),
]
LEGAL = [
    ("oferta", "Оферта"),
    ("payment", "Оплата и возврат"),
    ("privacy", "Политика конфиденциальности"),
    ("consent", "Согласие на обработку данных"),
]

TODO = []


def c(key):
    """Контакт из SITE; пустой — заметная заглушка + предупреждение при сборке."""
    v = SITE[key]
    if not v:
        TODO.append(key)
        return "[%s — не заполнено]" % key
    return v


def og(fmt):
    """Фрагмент с ОГРНИП; пока номера нет — пустая строка, на сайте ничего не торчит."""
    return fmt % SITE["ogrnip"] if SITE["ogrnip"] else ""


def phone_link():
    p = c("phone")
    digits = re.sub(r"[^\d+]", "", p)
    return '<a href="tel:%s">%s</a>' % (digits, p) if digits else p


def tg_url():
    t = SITE["tg"]
    return "https://t.me/%s" % t if t else "contact.html"


def tg_link():
    t = c("tg")
    return '<a href="%s" target="_blank" rel="noopener">@%s</a>' % (tg_url(), t) if SITE["tg"] else t


def wordmark():
    return '<span class="brand__mark">VALORA</span>'


def header(slug):
    links = "\n".join(
        '      <a href="%s.html"%s>%s</a>' % (s, ' aria-current="page"' if s == slug else "", t)
        for s, t in NAV)
    return """<header class="top{solid}">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Valora, на главную">{wm}</a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="nav">Меню</button>
    <nav class="nav" id="nav">
{links}
    </nav>
    <a class="btn" href="{tg}"{ext}>Написать в Telegram</a>
  </div>
</header>""".format(wm=wordmark(), links=links, tg=tg_url(), solid="" if slug == "index" else " top--solid",
                    ext=' target="_blank" rel="noopener"' if SITE["tg"] else "")


def footer():
    nav = "\n".join('        <li><a href="%s.html">%s</a></li>' % (s, t) for s, t in NAV)
    legal = "\n".join('    <a href="%s.html">%s</a>' % (s, t) for s, t in LEGAL)
    return """<footer class="foot">
  <div class="wrap">
    <div class="foot__grid">
      <div>
        <a class="brand" href="index.html">{wm}</a>
        <p class="foot__tag">Посадочная страница, лид-магнит и чат-бот для малого бизнеса.</p>
      </div>
      <ul>
{nav}
      </ul>
      <div class="foot__req">
        <p>{org}</p>
        <p>ИНН {inn}</p>
        {ogrnip}
        <p>{city}</p>
        <p>{phone}</p>
        <p>Telegram {tg}</p>
      </div>
    </div>
    <div class="foot__legal">
{legal}
    <span>© 2026 Valora</span>
    </div>
    <div class="foot__mega" aria-hidden="true">VALORA</div>
  </div>
</footer>""".format(wm=wordmark(), nav=nav, legal=legal, org=SITE["org"], inn=SITE["inn"],
                    ogrnip=og("<p>ОГРНИП %s</p>"), city=SITE["city"], phone=phone_link(), tg=tg_link())


NBSP = [
    (re.compile(r"(\d) (\d{3})"), r"\1&nbsp;\2"),        # 20 000
    (re.compile(r"(\d) (₽|%|дн|рабоч|календ|банк|час|лет|мин|мес)"), r"\1&nbsp;\2"),
    (re.compile(r" (—|–) "), r"&nbsp;\1 "),                  # тире не в начале строки
    (re.compile(r"(^|[\s>(«])([а-яёА-ЯЁ]{1,2}) (?=[^\s<])"), r"\1\2&nbsp;"),  # предлоги
]


def typo(html):
    """Неразрывные пробелы в тексте, но не внутри тегов."""
    parts = re.split(r"(<[^>]+>)", html)
    for i, part in enumerate(parts):
        if part.startswith("<"):
            continue
        for rx, rep in NBSP:
            part = rx.sub(rep, part)
        parts[i] = part
    return "".join(parts)


def page(slug, title, desc, body, doc=False):
    body = typo(body)
    if doc:
        dnav = "\n".join(
            '      <a href="%s.html"%s>%s</a>' % (s, ' aria-current="page"' if s == slug else "", t)
            for s, t in LEGAL)
        body = """<main class="doc">
  <div class="wrap">
    <nav class="doc-nav" aria-label="Документы">
{dnav}
    </nav>
{body}
  </div>
</main>""".format(dnav=dnav, body=body)
    else:
        if slug != "index":
            body = body.replace("<h1>", "<h1 data-split>", 1)
        body = '<main%s>\n%s\n</main>' % ("" if slug == "index" else ' class="page-top"', body)
    full_title = title if slug == "index" else "%s — Valora" % title
    url = SITE["base"] + "/" + ("" if slug == "index" else slug + ".html")
    return """<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta property="og:type" content="website">
<meta property="og:locale" content="ru_RU">
<meta property="og:site_name" content="Valora">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}/img/og-dark.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<link rel="icon" href="img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<link rel="preload" href="fonts/Unbounded-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/GolosText-cyrillic.woff2" as="font" type="font/woff2" crossorigin>
{preload}<script>document.documentElement.classList.add('js')</script>
<link rel="stylesheet" href="styles.css">
</head>
<body>
<div class="progress" aria-hidden="true"></div>
{header}
{body}
{footer}
<script src="script.js"></script>
</body>
</html>
""".format(t=full_title, d=desc, url=url, base=SITE["base"], header=header(slug),
           body=body, footer=footer(), preload=PRELOAD if slug == "index" else "")


# Первый кадр героя грузим сразу: десктопный и телефонный варианты — по ширине экрана.
PRELOAD = ('<link rel="preload" as="image" href="frames/hero/d/0001.webp" media="(min-aspect-ratio: 1/1)">\n'
           '<link rel="preload" as="image" href="frames/hero/m/0001.webp" media="(max-aspect-ratio: 99/100)">\n')


# ---------------------------------------------------------------------------
# Общие куски
# ---------------------------------------------------------------------------

def cta(title, text):
    return """<section class="cta">
  <div class="wrap">
    <h2 data-split>{title}</h2>
    <p class="lead rv">{text}</p>
    <div class="actions rv" style="--i:2">
      <a class="btn" href="{tg}">Написать в Telegram</a>
      <a class="btn btn--ghost" href="contact.html">Все контакты</a>
    </div>
  </div>
</section>""".format(title=title, text=text, tg=tg_url())


# Состав обёртки (главная: раскрывающиеся строки, бегущая строка).
# Деньги и сроки — из договора (Valora/dogovor/build_dogovor.py: п. 3.1, 6.2, Приложение № 1).
# Цены по позициям — PRICE_ROWS ниже; менять только вместе с Приложением № 1.
SERVICES = [
    ("Собираем", [
        ("Посадочная страница",
         "Одностраничный сайт с формой заявки: тексты под вашу нишу, ваш продукт и ваши цены. Переезжает на ваш домен и хостинг, заявки уходят в вашу таблицу или почту."),
        ("Лид-магнит",
         "Гид, чек-лист или разбор в PDF под вашу нишу. Его забирают в обмен на контакт, даже если покупать пока не готовы."),
        ("Чат-бот в Telegram",
         "Сразу отдаёт лид-магнит, отвечает на частые вопросы, спрашивает кнопками то, что вам нужно знать до разговора, и присылает контакт вам. Работает на вашем аккаунте."),
    ]),
    ("Подсказываем", [
        ("Каналы и подрядчики",
         "Два-три канала под вашу нишу и чек, как выбрать подрядчика по трафику и какую задачу ему поставить. Рекламу мы не размещаем и кампании не ведём."),
        ("Видеоинструкция",
         "Ролик о том, как поставить страницу и бота на ваш домен и аккаунт, если вы переносите их сами."),
    ]),
]


def svc_groups():
    """Главная: группы, описание раскрывается при наведении или нажатии."""
    out = []
    for g, (name, items) in enumerate(SERVICES):
        lis = "\n".join(
            '        <li class="svci"><div class="svci__name">%s</div><div class="svci__desc"><p>%s</p></div></li>' % (n, d)
            for n, d in items)
        out.append('    <div class="svcgroup rv" style="--i:%d">\n      <h3 class="svcgroup__name">%s</h3>\n'
                   '      <ul class="svcl">\n%s\n      </ul>\n    </div>' % (min(g, 3), name, lis))
    return '<div class="svcgroups">\n%s\n  </div>' % "\n".join(out)


def marquee():
    names = [n for _, items in SERVICES for n, _d in items] + ["Ваш домен", "Ваш аккаунт бота", "Заявки вам напрямую"]
    spans = "".join("<span>%s</span>" % n for n in names)
    return '<div class="marquee" aria-hidden="true"><div class="marquee__track">%s%s</div></div>' % (spans, spans)



REQ = """<div class="req">
      <p><b>Исполнитель</b></p>
      <p>{org}</p>
      <p>ИНН {inn}</p>
      {ogrnip}
      <p>{city}</p>
      <p>Телефон: {phone}</p>
      <p>Telegram: {tg}</p>
    </div>"""


def req():
    return REQ.format(org=SITE["org"], inn=SITE["inn"], ogrnip=og("<p>ОГРНИП %s</p>"), city=SITE["city"],
                      phone=phone_link(), tg=tg_link())


# ---------------------------------------------------------------------------
# Страницы
# ---------------------------------------------------------------------------

STAGES = [
    ("Разговор", "15–20 минут. Что продаёте, кому и по какой цене. Скажем, подходит ли связка вашей нише, а если нет, не будем её продавать."),
    ("Материалы", "Описание продукта, цены, фото, домен и аккаунт для бота. Короткий бриф пришлём сами, заполнить его можно за вечер."),
    ("Сборка", "5–7 рабочих дней: гид, страница, бот и рекомендации. Промежуточные версии показываем, править по ходу проще, чем в конце."),
    ("Передача", "Страница на вашем домене, бот на вашем аккаунте, заявки идут вам. Плюс рекомендации, чек-лист и видеоинструкция."),
]


def stages():
    items = "\n".join(
        '    <div class="stage rv" style="--i:%d"><span class="stage__n">Шаг %d</span><h3>%s</h3><p>%s</p></div>' % (i, i + 1, h, p)
        for i, (h, p) in enumerate(STAGES))
    return '<div class="stages">\n%s\n  </div>' % items


def steps_scene():
    """Четыре шага работы поверх сцены «хаос превращается в порядок»: шаг меняется вместе с прокруткой."""
    n = len(STAGES)
    layers = []
    for i, (h, p) in enumerate(STAGES):
        a = 0 if i == 0 else round(i / n - 0.02, 3)
        b = 1 if i == n - 1 else round((i + 1) / n - 0.02, 3)
        layers.append(
            '    <div class="scrub-layer layer-mid step-layer" data-show="%s %s">\n'
            '      <div class="wrap"><span class="stage__n">Шаг %d из %d</span><h3>%s</h3><p>%s</p></div>\n'
            '    </div>' % (a, b, i + 1, n, h, p))
    return """<section class="scrub scrub--steps" id="kak" data-seq="order" data-d="80" data-m="48" data-bg="#000">
  <div class="scrub-stage">
    <canvas class="scrub-canvas" aria-hidden="true"></canvas>
    <div class="scrub-shade"></div>
    <div class="scrub-layer steps-head" data-show="0 1">
      <div class="wrap">
        <h2>Как идёт работа</h2>
        <p class="lead">От разговора до передачи около полутора недель. Рекламный бюджет вы тратите сами, площадкам напрямую.</p>
      </div>
    </div>
{layers}
  </div>
</section>""".replace("{layers}", "\n".join(layers))


def cta_scene(title, text):
    """Финал: камера влетает в кольцо света, на последних кадрах проявляется призыв."""
    return """<section class="scrub scrub--cta" id="kontakt" data-seq="portal" data-d="72" data-m="44" data-bg="#000">
  <div class="scrub-stage">
    <canvas class="scrub-canvas" aria-hidden="true"></canvas>
    <div class="scrub-shade"></div>
    <div class="scrub-layer layer-mid cta-layer" data-show="0.5 1">
      <div class="wrap">
        <h2>{title}</h2>
        <p class="lead">{text}</p>
        <div class="actions">
          <a class="btn" href="{tg}">Написать в Telegram</a>
          <a class="btn btn--ghost" href="contact.html">Все контакты</a>
        </div>
      </div>
    </div>
  </div>
</section>""".format(title=title, text=text, tg=tg_url())


def p_index():
    return page("index",
        "Valora — клиенты из рекламы: сначала посадочная страница, гид и бот",
        "Помогаем получать клиентов из рекламы. Сначала за 5–7 рабочих дней собираем посадочную страницу, лид-магнит и чат-бот и передаём вам, потом подсказываем каналы и как запустить рекламу.",
        """<section class="scrub" id="top" data-seq="hero" data-d="96" data-m="56" data-bg="#000">
  <div class="scrub-stage">
    <canvas class="scrub-canvas" aria-hidden="true"></canvas>
    <div class="scrub-shade"></div>
    <div class="scrub-layer hero-copy" data-show="0 0.34">
      <div class="wrap">
        <h1 data-split>Клиенты из рекламы начинаются со страницы</h1>
        <p class="lead">Без посадочной страницы, гида и бота реклама сливает бюджет: человек заходит и уходит, не оставив контакта. Поэтому сначала мы собираем их за 5–7 рабочих дней и передаём вам, а потом подсказываем каналы и как запустить рекламу. Рекламный бюджет вы платите площадкам сами.</p>
        <div class="actions">
          <a class="btn" href="{tg}">Обсудить задачу</a>
          <a class="btn btn--ghost" href="services.html">Цены и порядок</a>
        </div>
      </div>
    </div>
    <div class="scrub-layer hero-sub" data-show="0.62 1">
      <div class="wrap"><p>Сначала страница. Потом реклама.</p></div>
    </div>
    <div class="scrub-layer hero-mega" data-show="0.52 1" aria-hidden="true">
      <div class="wrap"><b>VALORA</b></div>
    </div>
    <div class="scrub-layer scroll-hint">Листайте</div>
  </div>
</section>

<section class="manifest">
  <div class="wrap">
    <p data-words>Реклама приводит людей, но клиентами они становятся не сразу. Поэтому сначала собираем то, куда реклама приведёт: страницу с понятным предложением, гид, за которым не страшно оставить контакт, и бота, который отвечает сразу, а не завтра.</p>
  </div>
</section>

{marquee}

<section class="band" id="shagi">
  <div class="wrap">
    <div class="head">
      <h2 data-split>Два шага до клиентов</h2>
      <p class="lead rv">Порядок важен. Реклама без страницы тратит деньги впустую, поэтому первым оплачивается и делается первый шаг.</p>
    </div>
    <div class="rows">
      <div class="row rv">
        <p class="label">Шаг 1. Оплата вперёд, 20 000 ₽</p>
        <div><h3>Посадочная страница, лид-магнит и чат-бот</h3><p>Собираем за 5–7 рабочих дней под вашу нишу и передаём вам: страница на вашем домене, бот на вашем аккаунте. Вместе с ними идут каналы, рекомендации по рекламе и видеоинструкция.</p></div>
      </div>
      <div class="row rv">
        <p class="label">Шаг 2. Реклама, ваш бюджет от 10 000 ₽</p>
        <div><h3>Запускаете рекламу, мы подсказываем как</h3><p>Деньги вы платите площадкам и подрядчикам напрямую. Мы выбираем два-три канала под вашу нишу и чек, пишем рекомендации и задание подрядчику, а по вашей статистике подсказываем, что поправить. Саму рекламу не размещаем.</p></div>
      </div>
      <div class="row rv">
        <p class="label">Если не окупилось</p>
        <div><h3>Вернём 20 000 ₽ за первый шаг</h3><p>Если за 90 дней люди, пришедшие через страницу и бота, заплатили вам меньше 20 000 ₽, а вы выполнили условия возврата. <a href="payment.html">Какие условия</a>.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="band" id="uslugi">
  <div class="wrap">
    <div class="head">
      <h2 data-split>Что входит в первый шаг</h2>
      <p class="lead rv">Три вещи, которые работают вместе, и подсказки, как запустить к ним рекламу. Наведите на строку, чтобы увидеть, что внутри.</p>
    </div>
    {groups}
    <div class="actions rv"><a class="btn btn--ghost" href="services.html">Состав и цены</a></div>
  </div>
</section>

<section class="band band--tone">
  <div class="wrap">
    <div class="head">
      <h2 data-split>Так это видит ваш клиент</h2>
      <p class="lead rv">Человек пришёл с рекламы. Просить у него сразу деньги рано, поэтому ему предлагают сначала забрать полезный гид. Так в вашей базе оказываются и те, кто купит не сегодня.</p>
    </div>
    <div class="rows">
      <div class="row rv">
        <p class="label">На странице</p>
        <div><h3>Понятное предложение вместо тумана</h3><p>Что вы продаёте, кому и за сколько. Рядом с кнопкой «Записаться» есть вариант попроще: забрать гид и подумать.</p></div>
      </div>
      <div class="row rv">
        <p class="label">В боте</p>
        <div><h3>Гид приходит сразу, ночью и в выходные тоже</h3><p>Бот отдаёт файл, отвечает на частые вопросы и спрашивает кнопками то, что вам нужно знать до разговора. <a href="works.html">Пример переписки</a> есть на странице «Работы».</p></div>
      </div>
      <div class="row rv">
        <p class="label">У вас</p>
        <div><h3>Заявка в ваш Telegram</h3><p>Контакт и ответы приходят вам напрямую. Через нас заявки не идут, а продаёте вы сами: в ваш разговор с клиентом мы не вмешиваемся.</p></div>
      </div>
    </div>
  </div>
</section>

{steps}

<section class="band">
  <div class="wrap">
    <div class="head">
      <h2 data-split>Деньги и доступы остаются у вас</h2>
      <p class="lead rv">Самое неприятное в работе с подрядчиком: аккаунты и бюджет оказываются у него. Здесь устроено наоборот.</p>
    </div>
    <div class="rows">
      <div class="row rv">
        <p class="label">Бюджет на трафик</p>
        <div><h3>Платите площадкам и подрядчикам напрямую</h3><p>От 10 000 ₽, со своего счёта. Мы эти деньги не принимаем и не распоряжаемся ими: рекламу не размещаем и кампании не ведём.</p></div>
      </div>
      <div class="row rv">
        <p class="label">Домен и аккаунты</p>
        <div><h3>Страница на вашем домене, бот на вашем аккаунте</h3><p>Всё оформлено на вас и работает без нас. Передаём вместе с видеоинструкцией, как это поставить.</p></div>
      </div>
      <div class="row rv">
        <p class="label">Заявки и данные</p>
        <div><h3>Оператор данных клиентов — вы</h3><p>Заявки идут прямо в вашу таблицу или Telegram. Мы их не получаем, не храним и не обрабатываем.</p></div>
      </div>
    </div>
  </div>
</section>

{cta}""".format(tg=tg_url(), marquee=marquee(), groups=svc_groups(), steps=steps_scene(), cta=cta_scene(
            "Расскажите, чем вы занимаетесь",
            "За один разговор поймём, подходит ли вашей нише реклама с такой связкой, и назовём каналы, с которых стоит начать. Если не подходит, так и скажем.")))


# Цены по позициям и срок — Приложение № 1 к договору (Valora/dogovor/build_dogovor.py, MATERIALS_TERM, rows).
# Итого 20 000 ₽ = фиксированная часть, п. 3.1 договора. Менять вместе с договором.
PRICE_ROWS = [
    ("6 000 ₽", "Лид-магнит",
     "Гид, чек-лист или разбор в PDF под вашу нишу. Его забирают в обмен на контакт."),
    ("5 000 ₽", "Чат-бот",
     "Отдаёт лид-магнит сразу, отвечает на частые вопросы и передаёт вам контакт. Работает на вашем аккаунте."),
    ("5 000 ₽", "Посадочная страница",
     "Одностраничный сайт с формой заявки. Размещается на вашем домене и хостинге."),
    ("2 500 ₽", "Каналы и рекомендации",
     "Подбор каналов продвижения под нишу и чек, рекомендации по трафику, по выбору подрядчика и постановке ему задачи."),
    ("1 500 ₽", "Видеоинструкция",
     "Как перенести страницу и бота на ваши ресурсы, если вы делаете это сами."),
]


def price_rows():
    rows = "\n".join(
        '      <div class="row"><p class="label price">{p}</p><div><h3>{n}</h3><p>{d}</p></div></div>'.format(p=p, n=n, d=d)
        for p, n, d in PRICE_ROWS)
    total = ('      <div class="row row--total"><p class="label price">20 000 ₽</p><div><h3>Всё вместе</h3>'
             '<p>Фиксированная часть. Оплачивается один раз, по ссылке ЮKassa после того, как мы согласовали состав. '
             'Обычно сборка занимает 5–7 рабочих дней, по договору — до 10, считая с даты, когда вы передали материалы.</p></div></div>')
    return rows + "\n" + total


def p_services():
    return page("services",
        "Услуги и цены",
        "Клиенты из рекламы: шаг 1 — посадочная страница, лид-магнит и чат-бот за 20 000 ₽ вперёд, шаг 2 — реклама на вашем бюджете. Возврат, если за 90 дней не окупилось.",
        """<section class="hero">
  <div class="wrap">
    <h1>Услуги и цены</h1>
    <p class="lead">Клиентов приводит реклама, но начинать нужно со страницы, поэтому она оплачивается первой. Цена шага 1 фиксированная и известна до начала. Бюджет на рекламу вы тратите сами и платите площадкам напрямую.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="head">
      <h2>Шаг 1. Страница, гид и бот</h2>
      <p class="lead">Оплата вперёд, одним платежом. Сроки считаются с момента, как вы передали материалы: описание продукта, цены, фото, доступы.</p>
    </div>
    <div class="rows">
{price}
    </div>
    <p class="note after">{vat} На каждую оплату формируется чек.</p>
  </div>
</section>

<section class="band band--tone">
  <div class="wrap">
    <div class="head">
      <h2>Шаг 2 и остальные условия</h2>
    </div>
    <div class="rows">
      <div class="row">
        <p class="label">Реклама</p>
        <div><h3>Ваш бюджет от 10 000 ₽, платите напрямую</h3><p>Площадкам и подрядчикам, со своего счёта. Мы выбираем каналы, пишем рекомендации и задание подрядчику, а рекламу не размещаем и кампании не ведём. Эти деньги к нам не поступают, в стоимость не входят и не возвращаются.</p></div>
      </div>
      <div class="row">
        <p class="label">Возврат</p>
        <div><h3>Не окупилось за 90 дней — вернём 20 000 ₽</h3><p>Окупилось значит: люди, которые пришли через переданные страницу и бота, заплатили вам не меньше 20 000 ₽ за 90 дней после передачи. Возврат действует при четырёх условиях с вашей стороны, они описаны на странице <a href="payment.html">«Оплата и возврат»</a>.</p></div>
      </div>
      <div class="row">
        <p class="label">Переменная часть</p>
        <div><h3>10 % чистой прибыли — право исполнителя</h3><p>Не обязанность и не гарантия: ни заявок, ни клиентов она не обещает. Считается по вашему собственному учёту и предъявляется отдельным требованием.</p></div>
      </div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="head">
      <h2>Как оплатить</h2>
    </div>
    <div class="rows">
      <div class="row">
        <p class="label">Способ</p>
        <div><p>Банковской картой или через СБП на защищённой странице ЮKassa. Ссылку на оплату присылаем после того, как согласовали состав работ.</p></div>
      </div>
      <div class="row">
        <p class="label">Документы</p>
        <div><p>Работаем по <a href="oferta.html">публичной оферте</a>: оплата означает её принятие. Нужен подписанный договор — пришлём, условия в нём те же.</p></div>
      </div>
      <div class="row">
        <p class="label">Результат</p>
        <div><p>Передаём электронно: ссылки, файлы, доступы и видеоинструкцию. Физической доставки нет.</p></div>
      </div>
    </div>
  </div>
</section>

{cta}""".format(price=price_rows(), vat=TAX["vat_short"], cta=cta(
            "Посчитаем под вашу нишу",
            "Назовите продукт, средний чек и регион — прикинем, подходит ли вам реклама, с каких каналов начать и какой бюджет нужен на старте.")))


FAQ = [
    ("Почему сначала платить за страницу, а не за рекламу?",
     "Реклама без страницы — деньги в никуда: человек кликает, не находит понятного предложения и уходит. Поэтому порядок такой: сначала собираем то, куда реклама приведёт, и только потом вы тратите рекламный бюджет. Первый шаг оплачивается вперёд, а возврат за 90 дней страхует вас, если связка не окупилась."),
    ("Вы сами запустите рекламу?",
     "Нет. Рекламу размещаете вы или подрядчик, которому вы платите напрямую. Мы подбираем каналы под вашу нишу и чек, пишем рекомендации и задание подрядчику и подсказываем по вашей статистике, что поправить."),
    ("Чем это отличается от рекламного агентства?",
     "Агентство ведёт рекламу. Мы делаем то, куда реклама приводит: страницу, гид и бота, которые превращают посетителей в контакты, и подсказываем, где и как запускать трафик. Сами рекламу не размещаем и вашими рекламными деньгами не распоряжаемся."),
    ("Какие ниши подходят?",
     "Услуги с консультацией перед покупкой: психологи и коучи, юристы, мебель и кухни на заказ, ремонт, недвижимость, онлайн-школы, клиники. Хуже всего импульсные покупки с низким чеком: там гид лишний, человек и так купит или уйдёт."),
    ("Что нужно от меня?",
     "Описание продукта и цен, фото или разрешение взять стоковые, домен и аккаунт в Telegram для бота. Если домена нет, поможем выбрать и подключить. Сроки идут с момента, как всё это у нас."),
    ("Сколько будет заявок?",
     "Заранее не знает никто, и цифр мы не обещаем. Это зависит от бюджета на трафик, ниши, чека и от того, как быстро вы отвечаете. Поэтому гарантия у нас другая: состав и сроки работ и возврат, если не окупилось."),
    ("Что значит «окупилось» и когда вернёте деньги?",
     "Окупилось — когда люди, пришедшие через переданные страницу и бота, за 90 дней после передачи заплатили вам не меньше 20 000 ₽. Если этого не случилось, а вы выполнили четыре условия (вели трафик не меньше 45 дней и потратили на него не меньше 10 000 ₽, отвечали на заявки в течение суток, присылали статистику по запросу и вели чек-лист внедрения), мы вернём 20 000 ₽. Бюджет на трафик не возвращается: он идёт не нам."),
    ("Что за переменная часть?",
     "Право исполнителя получить 10 % чистой прибыли с продаж, пришедших через наши материалы, по вашему собственному учёту. Это не обязанность и не гарантия заявок. Условия — в оферте, п. 3.3–3.4."),
    ("А если результат не понравится?",
     "После передачи у вас три дня, чтобы принять работу или прислать замечания. Доработки по обоснованным замечаниям делаем. Если откажетесь до начала работы, вернём оплату полностью, в процессе — за вычетом того, что уже сделано, по ценам из таблицы."),
]


def p_how():
    faq = "\n".join("""      <details>
        <summary>{q}</summary>
        <div><p>{a}</p></div>
      </details>""".format(q=q, a=a) for q, a in FAQ)
    return page("how",
        "Как работаем",
        "От первого разговора до работающей связки: шаги, сроки и что нужно от вас.",
        """<section class="hero">
  <div class="wrap">
    <h1>Как работаем</h1>
    <p class="lead">Сначала страница, потом реклама. От разговора до передачи обычно полторы недели, из них 5–7 рабочих дней на сборку. Рекламу вы запускаете после передачи.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="steps">
      <div class="step">
        <div><h3>Разговор</h3><p class="when">15–20 минут, бесплатно</p></div>
        <p>Что продаёте, кому, по какой цене и откуда сейчас приходят клиенты. Скажем, подходит ли связка вашей нише, а если нет — не будем её продавать.</p>
      </div>
      <div class="step">
        <div><h3>Оплата первого шага</h3><p class="when">20 000 ₽, в течение 3 дней</p></div>
        <p>Согласуем состав работ и присылаем ссылку на оплату через ЮKassa. Оплата вперёд: на странице, гиде и боте строится вся реклама. Оплата — это принятие оферты; нужен подписанный договор — пришлём.</p>
      </div>
      <div class="step">
        <div><h3>Материалы от вас</h3><p class="when">с этого момента идёт срок</p></div>
        <p>Описание продукта и цен, фото, домен, аккаунт для бота. Короткий бриф пришлём сами, заполнить его можно за вечер.</p>
      </div>
      <div class="step">
        <div><h3>Сборка</h3><p class="when">5–7 рабочих дней, по договору до 10</p></div>
        <p>Пишем гид, собираем страницу и бота, подбираем каналы и готовим рекомендации. Промежуточные версии показываем: править по ходу проще, чем в конце.</p>
      </div>
      <div class="step">
        <div><h3>Передача</h3><p class="when">3 дня на приёмку</p></div>
        <p>Страница переезжает на ваш домен, бот на ваш аккаунт, заявки идут вам. Вместе с этим передаём рекомендации, чек-лист внедрения и видеоинструкцию.</p>
      </div>
      <div class="step">
        <div><h3>Шаг 2. Запуск рекламы</h3><p class="when">ваш бюджет, от 10 000 ₽</p></div>
        <p>Вы запускаете два-три канала сами или через подрядчика, которому ставите задачу по нашим рекомендациям. Деньги идут площадкам напрямую. Рекламу мы не размещаем.</p>
      </div>
      <div class="step">
        <div><h3>Первые 90 дней</h3><p class="when">статистика и чек-лист</p></div>
        <p>Вы ведёте чек-лист внедрения и по запросу присылаете статистику кабинетов и обращений, не чаще раза в 14 дней. По этим цифрам подсказываем, что поправить. На них же держится возврат, если не окупилось.</p>
      </div>
    </div>
  </div>
</section>

<section class="band band--tone">
  <div class="wrap">
    <div class="head">
      <h2>Частые вопросы</h2>
    </div>
    <div class="faq">
{faq}
    </div>
  </div>
</section>

{cta}""".format(faq=faq, cta=cta(
            "Начнём с разговора",
            "Пятнадцать минут, чтобы понять, есть ли смысл. Ничего не обязывает.")))


# Скриптованная переписка демо-бота «Опоры» (реплики из bot-psy/content.py). Живой бот не нужен.
CHAT_SCRIPT = [
    ("bot", "Здравствуйте. Это бот практики «Опора». Задам пару коротких вопросов и отдам гид «Почему терапия не приносит облегчения»."),
    ("keys", ["Хорошо, начнём"], 0),
    ("bot", "С чем сейчас сложнее всего?"),
    ("keys", ["Тревога, бессонница", "Выгорание, апатия", "Отношения, границы"], 0),
    ("bot", "Как давно это длится?"),
    ("keys", ["Несколько недель", "Несколько месяцев", "Больше года"], 1),
    ("bot", "Спасибо. Держите гид: там разобрано, почему так бывает и что с этим делать."),
    ("file", "Почему терапия не приносит облегчения", "PDF, 15 страниц"),
    ("bot", "Если захотите разобрать это вживую, запишитесь на встречу-знакомство."),
    ("keys", ["Записаться", "Пока почитаю"], 0),
]


def chat_side():
    """Окно переписки и карточка заявки: статичная картинка того, что видит клиент и что получает владелец."""
    feed = []
    for item in CHAT_SCRIPT:
        kind = item[0]
        if kind == "bot":
            feed.append('<div class="msg msg--bot">%s</div>' % item[1])
        elif kind == "file":
            feed.append('<div class="msg msg--bot msg--file"><i>PDF</i><div><b>%s</b><span>%s</span></div></div>'
                        % (item[1], item[2]))
        else:
            keys, pick = item[1], item[2]
            feed.append('<div class="keys">%s</div>' % "".join(
                '<span%s>%s</span>' % (' data-pick' if k == pick else "", t) for k, t in enumerate(keys)))
            feed.append('<div class="msg msg--me">%s</div>' % keys[pick])
    return """<div class="demo__side">
      <div class="chat" role="img" aria-label="Пример переписки клиента с ботом">
        <div class="chat__head"><i>О</i><div><b>Опора</b><span>бот практики</span></div></div>
        <div class="chat__feed">
          {feed}
        </div>
      </div>
      <div class="lead-card">
        <p class="label">Заявка в ваш Telegram</p>
        <b>Тревога, бессонница — несколько месяцев</b>
        <span>Скачал гид, хочет на встречу-знакомство</span>
      </div>
      <p class="demo__cap">Демо-бот для ниши «психология». Под вашу нишу — свои вопросы и свой гид.</p>
    </div>""".format(feed="\n          ".join(feed))


def p_works():
    return page("works",
        "Работы",
        "Демо-проекты Valora: посадочная страница психолога, три гида-лид-магнита, чат-бот и сайт клиники.",
        """<section class="hero">
  <div class="wrap">
    <h1>Работы</h1>
    <p class="lead">Здесь демо-проекты: они сделаны, чтобы показать формат целиком, от страницы до бота. Имена специалистов, отзывы, цены и контакты в них вымышленные. Работы для заказчиков появятся здесь с их согласия.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <article class="work">
      <img class="work__img" src="img/work-opora.jpg" width="1200" height="760" alt="Первый экран посадочной страницы «Опора» — частная практика психолога" loading="lazy">
      <div>
        <p class="label">Посадочная страница</p>
        <h3>«Опора» — частная практика психолога</h3>
        <p>Одна страница с записью на встречу-знакомство, ответами на страхи перед первой сессией и гидом в обмен на контакт. Отзывы анонимные: в психологии именные нарушают конфиденциальность.</p>
        <div class="actions"><a class="btn btn--ghost" href="https://yamizxcq.github.io/opora-psy/" target="_blank" rel="noopener">Открыть страницу</a></div>
      </div>
    </article>
    <article class="work">
      <img class="work__img" src="img/work-oliva.jpg" width="1200" height="750" alt="Первый экран сайта стоматологии «Олива»" loading="lazy">
      <div>
        <p class="label">Посадочная страница и бот</p>
        <h3>«Олива» — стоматология в Барнауле</h3>
        <p>Сайт с кинематографичной прокруткой и бот для записи в мессенджере MAX: после записи показывает, как заявку увидит администратор клиники.</p>
        <div class="actions"><a class="btn btn--ghost" href="https://valora-studio.github.io/oliva-dental/" target="_blank" rel="noopener">Открыть сайт</a></div>
      </div>
    </article>
    <article class="work">
      <div class="guides">
        <img src="img/work-guide-psy.jpg" width="600" height="1067" alt="Обложка гида для психолога" loading="lazy">
        <img src="img/work-guide-realty.jpg" width="600" height="1067" alt="Обложка гида для агентства недвижимости" loading="lazy">
        <img src="img/work-guide-school.jpg" width="600" height="1067" alt="Обложка гида для онлайн-школы" loading="lazy">
      </div>
      <div>
        <p class="label">Лид-магниты</p>
        <h3>Три гида для трёх ниш</h3>
        <p>Психология, недвижимость, онлайн-школа: по 15 страниц, формат под экран телефона. Каждый отвечает на вопрос, который человек задаёт себе до покупки, и только потом рассказывает о продукте.</p>
      </div>
    </article>
    <article class="work demo">
      <div>
        <p class="label">Чат-бот</p>
        <h3>Бот «Опоры» в Telegram</h3>
        <p>Отдаёт гид сразу после запроса, отвечает на частые вопросы и передаёт контакт специалисту. Рядом показано, как это выглядит со стороны клиента и что в этот момент приходит владельцу практики.</p>
      </div>
      {chat}
    </article>
  </div>
</section>

{cta}""".format(chat=chat_side(), cta=cta(
            "Хотите такое же для своей ниши?",
            "Напишите, чем занимаетесь, — покажем, как связка выглядела бы у вас.")))


def p_contact():
    return page("contact",
        "Контакты",
        "Как связаться с Valora: Telegram, телефон и реквизиты индивидуального предпринимателя.",
        """<section class="hero">
  <div class="wrap">
    <h1>Контакты</h1>
    <p class="lead">Быстрее всего — в Telegram. Отвечаем в течение рабочего дня, по будням с 10 до 19 по Москве.</p>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <div class="contacts">
      <div><p class="label">Исполнитель</p><b>{org}</b></div>
      <div><p class="label">Telegram</p><b>{tg}</b></div>
      <div><p class="label">Телефон</p><b>{phone}</b></div>
      <div><p class="label">Где</p><b>{city}, работаем со всей Россией дистанционно</b></div>
    </div>
  </div>
</section>

<section class="band band--tone">
  <div class="wrap">
    <div class="head">
      <h2>Реквизиты</h2>
    </div>
    <div class="rows">
      <div class="row"><p class="label">Исполнитель</p><div><p>{org}</p></div></div>
      <div class="row"><p class="label">Статус</p><div><p>Индивидуальный предприниматель, {tax}</p></div></div>
      <div class="row"><p class="label">ИНН</p><div><p>{inn}</p></div></div>
      {ogrnip}
      <div class="row"><p class="label">Документы</p><div><p><a href="oferta.html">Оферта</a>, <a href="payment.html">оплата и возврат</a>, <a href="privacy.html">политика конфиденциальности</a>.</p></div></div>
    </div>
    <p class="note after">Когда вы пишете нам, мы получаем ваше имя и контакт — только чтобы ответить. Подробнее — в <a href="privacy.html">политике конфиденциальности</a>.</p>
  </div>
</section>""".format(tg=tg_link(), phone=phone_link(), city=SITE["city"], org=SITE["org"],
                     inn=SITE["inn"], tax=TAX["status"],
                     ogrnip=og('<div class="row"><p class="label">ОГРНИП</p><div><p>%s</p></div></div>')))


def p_payment():
    return page("payment",
        "Оплата и возврат",
        "Как оплатить услуги Valora через ЮKassa, как передаётся результат и как вернуть деньги, в том числе 20 000 ₽, если за 90 дней не окупилось.",
        """<h1>Оплата, передача результата и возврат</h1>
    <p class="meta">Редакция от {ed}. Условия дополняют <a href="oferta.html">публичную оферту</a>; при расхождении действует оферта.</p>

    <h2>1. Что оплачивается</h2>
    <p>Фиксированная часть стоимости услуг — 20 000 ₽: лид-магнит, чат-бот, посадочная страница, подбор каналов с рекомендациями и видеоинструкция. Состав и цены по позициям — на странице <a href="services.html">«Услуги и цены»</a>. {vat}</p>
    <p>Переменная часть (10 % чистой прибыли) — право исполнителя, а не обязанность. Она оплачивается отдельно и только если прибыль фактически получена, а исполнитель предъявил требование, — в порядке раздела 3 оферты.</p>
    <p>Бюджет на трафик исполнителю не платится: заказчик оплачивает рекламные площадки и подрядчиков напрямую.</p>

    <h2>2. Как оплатить</h2>
    <p>После согласования состава работ исполнитель присылает ссылку на оплату. Оплата проходит на защищённой странице платёжного сервиса ЮKassa (ООО НКО «ЮМани»):</p>
    <ul>
      <li>банковской картой: МИР, Visa, Mastercard;</li>
      <li>через Систему быстрых платежей (СБП);</li>
      <li>другими способами, которые ЮKassa показывает на странице оплаты.</li>
    </ul>
    <p>Данные карты вводятся на стороне ЮKassa и исполнителю не передаются. Срок оплаты — 3 банковских дня с момента получения ссылки. Оплата считается произведённой, когда деньги поступили исполнителю.</p>

    <h2>3. Чек</h2>
    <p>На каждую оплату исполнитель {receipt} и отправляет его на электронную почту или в мессенджер, указанные при оплате.</p>

    <h2>4. Как передаётся результат</h2>
    <p>Услуги оказываются дистанционно, физической доставки нет. Результат передаётся электронно: ссылки, файлы, доступы к боту и странице, видеоинструкция — по электронной почте или в мессенджере. Срок — до 10 рабочих дней с момента, как заказчик передал материалы для работы; обычно 5–7.</p>
    <p>После передачи у заказчика 3 календарных дня, чтобы принять работу или прислать мотивированные замечания. Если за 5 календарных дней ответа нет, услуги считаются принятыми.</p>

    <h2>5. Возврат</h2>
    <p><b>Отказ до начала работы.</b> Если заказчик отказался до того, как передал материалы и исполнитель приступил к работе, оплата возвращается полностью.</p>
    <p><b>Отказ в процессе.</b> Возвращается оплата за вычетом стоимости уже оказанных услуг — по ценам позиций со страницы «Услуги и цены» — и документально подтверждённых расходов исполнителя, связанных с заказом.</p>
    <p><b>Услуги не оказаны по вине исполнителя.</b> Оплата возвращается полностью.</p>
    <p><b>Не окупилось за 90 дней (п. 7.2 оферты).</b> Возвращается фиксированная часть — 20 000 ₽, — если за 90 календарных дней с даты подписания акта о передаче результатов люди, обратившиеся к заказчику через переданные страницу и чат-бот, оплатили ему товары, работы или услуги меньше чем на 20 000 ₽. Учитывается выручка: деньги, фактически поступившие заказчику, без вычета его расходов. Возврат действует при одновременном соблюдении заказчиком условий:</p>
    <ul>
      <li>заказчик привлекал трафик по переданным каналам не меньше 45 дней за этот срок и потратил на это не меньше 10 000 ₽;</li>
      <li>отвечал на обращения и заявки не позднее 24 часов с момента поступления;</li>
      <li>по запросу исполнителя, не чаще раза в 14 дней, передавал статистику рекламных кабинетов, сведения об обращениях, результатах их обработки и суммах оплат;</li>
      <li>вёл чек-лист внедрения рекомендаций с датами выполнения и направил его исполнителю не позднее 30-го дня срока и вместе с требованием о возврате.</li>
    </ul>
    <p>Требование направляется не позднее 10 календарных дней после окончания 90-дневного срока, со сведениями о выручке и документами, подтверждающими соблюдение условий. Исполнитель вернёт деньги на счёт, с которого они поступили, либо направит мотивированный отказ с указанием конкретного условия. Бюджет на трафик и оплата подрядчиков возврату не подлежат: исполнителю они не платились.</p>

    <h2>6. Заявление о возврате</h2>
    <p>Заявление направляется в Telegram {tg} с указанием даты оплаты, суммы и основания. Возврат производится тем же способом, которым была произведена оплата.</p>

    <h2>7. Ограничение ответственности</h2>
    <p>Исполнитель не гарантирует конкретного числа заявок, продаж или иных коммерческих показателей: они зависят от продукта, цены, бюджета на трафик и работы заказчика с обращениями. Гарантия исполнителя — состав и сроки работ по оферте и возврат по п. 7.2 оферты.</p>

    {req}""".format(ed=EDITION, tg=tg_link(), req=req(), vat=TAX["vat_short"], receipt=TAX["receipt"]), doc=True)


def p_oferta():
    return page("oferta",
        "Публичная оферта",
        "Договор-оферта на оказание маркетинговых услуг: предмет, стоимость, порядок оплаты, приёмки и возврата.",
        """<h1>Публичная оферта на оказание маркетинговых услуг</h1>
    <p class="meta">Редакция от {ed}. Опубликована по адресу {base}/oferta.html</p>

    <h2>1. Общие положения</h2>
    <p>1.1. Настоящий документ — публичная оферта в смысле п. 2 ст. 437 Гражданского кодекса РФ. {org}, ИНН {inn}{ogrnip}, применяющий специальный налоговый режим «Налог на профессиональный доход» (далее — Исполнитель), предлагает индивидуальным предпринимателям, юридическим лицам и гражданам (далее — Заказчик) заключить договор возмездного оказания маркетинговых услуг (далее — Договор) на условиях ниже.</p>
    <p>1.2. Акцептом оферты является оплата фиксированной части стоимости услуг по ссылке или счёту, выставленным Исполнителем после согласования заказа (п. 3 ст. 438 ГК РФ). С момента поступления оплаты Договор считается заключённым.</p>
    <p>1.3. Если Стороны подписали двусторонний договор на те же услуги, отношения регулируются подписанным договором, а оферта применяется в части, им не урегулированной.</p>
    <p>1.4. Услуги приобретаются Заказчиком для предпринимательской деятельности — продвижения его товаров, работ или услуг, — а не для личных, семейных или домашних нужд.</p>
    <p>1.5. Исполнитель вправе изменить оферту, опубликовав новую редакцию на сайте. Новая редакция не распространяется на Договоры, заключённые до её публикации.</p>

    <h2>2. Предмет</h2>
    <p>2.1. Исполнитель оказывает Заказчику услуги маркетингово-аналитического и информационно-консультационного характера: разрабатывает, готовит и передаёт Заказчику материалы, рекомендации и ссылки, относящиеся к возможным каналам продвижения товаров, работ или услуг Заказчика, а Заказчик принимает и оплачивает их.</p>
    <p>2.2. В состав услуг входят:</p>
    <ul>
      <li>разработка информационного продукта для конечного пользователя (лид-магнита) в формате PDF;</li>
      <li>разработка чат-бота;</li>
      <li>разработка посадочной страницы;</li>
      <li>подбор каналов продвижения, рекомендации по привлечению трафика, по выбору подрядчика и постановке ему задачи;</li>
      <li>видеоинструкция по переносу посадочной страницы и чат-бота на ресурсы Заказчика.</li>
    </ul>
    <p>2.3. Договор не является договором о распространении рекламы, о лидогенерации или агентским договором. Исполнитель не размещает рекламу, не ведёт рекламные кампании, не взаимодействует с площадками от имени Заказчика и не даёт гарантий по трафику, заявкам, клиентам или иным экономическим показателям. Применение рекомендаций и размещение материалов Заказчик выполняет своими силами.</p>
    <p>2.4. Результаты услуг размещаются и работают на ресурсах Заказчика: его домене, хостинге, учётных записях и аккаунтах. Обращения пользователей поступают Заказчику напрямую, минуя Исполнителя.</p>
    <p>2.5. Услуги считаются оказанными по факту передачи Заказчику материалов, а не по факту достижения коммерческих показателей.</p>

    <h2>3. Стоимость и сроки</h2>
    <p>3.1. Стоимость услуг состоит из фиксированной и переменной частей.</p>
    <p>3.2. Фиксированная часть — 20 000 (двадцать тысяч) рублей, в том числе: лид-магнит — 6 000 ₽; чат-бот — 5 000 ₽; посадочная страница — 5 000 ₽; подбор каналов и рекомендации — 2 500 ₽; видеоинструкция — 1 500 ₽.</p>
    <p>3.3. Переменная часть — 10 % чистой прибыли Заказчика за отчётный период, фактически полученной от реализации его товаров или услуг с использованием материалов и рекомендаций Исполнителя. Чистая прибыль — доход Заказчика, уменьшенный на документально подтверждённые расходы, непосредственно связанные с его получением; рассчитывается Заказчиком по данным своего учёта.</p>
    <p>3.4. Переменная часть является правом Исполнителя, а не его обязательством. Она не создаёт для Исполнителя обязанности обеспечить какой-либо объём трафика, обращений, заявок или клиентов, не является гарантированной и выплачивается, только если прибыль фактически получена и Исполнитель предъявил требование. Непредъявление требования за какой-либо период не лишает Исполнителя права предъявить его за последующие периоды.</p>
    <p>3.5. Расходы на рекламу, рекламные площадки и сервисы, а также услуги подрядчиков, привлечённых Заказчиком, в стоимость услуг не входят. Заказчик оплачивает их напрямую получателям; через Исполнителя эти деньги не проходят.</p>
    <p>3.6. Срок оказания услуг — до 10 (десяти) рабочих дней по каждой позиции, считая с даты, когда Заказчик передал материалы и сведения, необходимые для работы.</p>
    <p>3.7. {vat_oferta}</p>

    <h2>4. Порядок оплаты</h2>
    <p>4.1. Фиксированная часть оплачивается полностью в течение 3 (трёх) банковских дней с момента, когда Исполнитель выставил ссылку или счёт на оплату.</p>
    <p>4.2. Оплата производится безналично: банковской картой, через СБП или иным способом, доступным на странице платёжного сервиса ЮKassa, либо переводом на счёт Исполнителя.</p>
    <p>4.3. Оплата считается произведённой в момент поступления денежных средств Исполнителю.</p>
    <p>4.4. Переменная часть оплачивается в течение 3 (трёх) банковских дней с момента выставления Исполнителем требования и счёта за отчётный период.</p>
    <p>4.5. На каждую полученную сумму Исполнитель {receipt} и передаёт его Заказчику по электронной почте или в мессенджере.</p>

    <h2>5. Права и обязанности Сторон</h2>
    <p>5.1. Исполнитель обязуется: оказать услуги надлежащего качества в объёме и сроки по оферте; оформлять и направлять Заказчику акт оказанных услуг; по запросу Заказчика сообщать о ходе работы; не передавать третьим лицам полученные от Заказчика доступы и пароли; самостоятельно уплачивать налоги со своих доходов.</p>
    <p>5.2. Исполнитель вправе: получать от Заказчика сведения, без которых качественно оказать услуги невозможно; самостоятельно выбирать методы работы с учётом пожеланий Заказчика; привлекать третьих лиц, отвечая за них как за себя и не повышая стоимость услуг; приостановить работу при просрочке оплаты.</p>
    <p>5.3. Лица, которых для размещения рекламы и работы с трафиком привлекает Заказчик, в том числе по рекомендации Исполнителя, привлекаются Заказчиком от своего имени и за свой счёт. Исполнитель за их действия не отвечает, в расчётах с ними не участвует и вознаграждения от них не получает.</p>
    <p>5.4. Заказчик обязуется: своевременно оплачивать услуги; своевременно передавать материалы, сведения, доступы и согласования; принимать оказанные услуги в порядке раздела 6.</p>
    <p>5.5. Заказчик вправе: получать сведения о ходе работы; заявлять обоснованные замечания; отказаться от Договора, оплатив фактически оказанные услуги и понесённые Исполнителем расходы (раздел 7).</p>
    <p>5.6. Достоверность и законность сведений о товарах и услугах Заказчика, используемых в материалах, обеспечивает Заказчик, в том числе наличие необходимых лицензий и разрешений. Исполнитель не проводит правовую экспертизу материалов.</p>

    <h2>6. Сдача и приёмка</h2>
    <p>6.1. Передав результаты, Исполнитель направляет Заказчику акт оказанных услуг по электронной почте или в мессенджере.</p>
    <p>6.2. В течение 3 (трёх) календарных дней Заказчик возвращает подписанный акт либо мотивированный отказ с перечнем недостатков. По обоснованным замечаниям Стороны согласуют перечень и сроки доработок.</p>
    <p>6.3. Если за 5 (пять) календарных дней с даты направления акта Исполнитель не получил ни подписанного акта, ни мотивированного отказа, услуги считаются принятыми без замечаний.</p>

    <h2>7. Возврат денежных средств</h2>
    <p>7.1. При отказе Заказчика от Договора до начала оказания услуг оплата возвращается полностью. При отказе в процессе — за вычетом стоимости фактически оказанных услуг по ценам п. 3.2 и документально подтверждённых расходов Исполнителя, связанных с исполнением Договора. Если услуги не оказаны по вине Исполнителя, оплата возвращается полностью.</p>
    <p>7.2. Исполнитель обязуется вернуть Заказчику фиксированную часть стоимости услуг — 20 000 (двадцать тысяч) рублей, — если за 90 (девяносто) календарных дней с даты подписания акта о передаче результатов (далее — 90-дневный срок) у Заказчика не возникнет экономического эффекта, окупающего эту сумму. Эффект считается возникшим, если лица, обратившиеся к Заказчику через переданные Исполнителем посадочную страницу и/или чат-бот, в течение 90-дневного срока оплатили Заказчику его товары, работы или услуги в сумме не менее 20 000 (двадцати тысяч) рублей; учитывается выручка — денежные средства, фактически поступившие Заказчику, без вычета его расходов.</p>
    <p>7.3. Возврат по п. 7.2 производится при одновременном соблюдении Заказчиком в течение 90-дневного срока условий:</p>
    <ul>
      <li>Заказчик размещал рекламу и/или иным образом привлекал трафик по переданным каналам суммарно не менее 45 (сорока пяти) дней, израсходовав на это не менее 10 000 (десяти тысяч) рублей;</li>
      <li>Заказчик отвечал на поступившие обращения и заявки не позднее 24 (двадцати четырёх) часов с момента их поступления;</li>
      <li>Заказчик по запросу Исполнителя, не чаще одного раза в 14 (четырнадцать) календарных дней, предоставлял статистику рекламных кабинетов, сведения о количестве обращений, результатах их обработки и суммах оплат по ним;</li>
      <li>Заказчик вёл чек-лист внедрения рекомендаций с датами их фактического выполнения и направлял его Исполнителю не позднее 30-го (тридцатого) дня 90-дневного срока, а также вместе с требованием о возврате; форму чек-листа Исполнитель передаёт вместе с рекомендациями.</li>
    </ul>
    <p>7.4. Расходы Заказчика на рекламу, рекламные площадки и подрядчиков возврату не подлежат: Исполнителю они не уплачивались и в стоимость услуг не входили. Требование о возврате по п. 7.2 Заказчик направляет не позднее 10 (десяти) календарных дней после окончания 90-дневного срока, с приложением сведений о выручке и документов, подтверждающих соблюдение условий п. 7.3. Исполнитель возвращает деньги на счёт, с которого они поступили, либо направляет мотивированный отказ с указанием конкретного условия.</p>
    <p>7.5. Возврат производится тем же способом, которым была произведена оплата, либо на счёт, указанный Заказчиком. Порядок подачи заявления — на странице <a href="payment.html">«Оплата и возврат»</a>.</p>

    <h2>8. Ответственность</h2>
    <p>8.1. При нарушении обязательств возмещается прямой реальный ущерб. Упущенная выгода не возмещается.</p>
    <p>8.2. За просрочку оплаты более чем на 3 (три) рабочих дня Заказчик по письменному требованию уплачивает пеню 0,1 % от неоплаченной суммы за каждый день просрочки. За просрочку оказания услуг Исполнитель по письменному требованию уплачивает неустойку 0,1 % от стоимости просроченной услуги за день, но не более 10 % её стоимости.</p>
    <p>8.3. Стороны освобождаются от ответственности за неисполнение обязательств вследствие обстоятельств непреодолимой силы при условии незамедлительного уведомления другой Стороны. Если такие обстоятельства длятся дольше 10 (десяти) дней, любая Сторона вправе отказаться от Договора, произведя взаиморасчёт.</p>

    <h2>9. Конфиденциальность и персональные данные</h2>
    <p>9.1. Сведения о деятельности другой Стороны, полученные при исполнении Договора, конфиденциальны в течение срока Договора и 3 (трёх) лет после его прекращения, кроме сведений, которые общедоступны или должны быть раскрыты по закону.</p>
    <p>9.2. Оператором персональных данных пользователей посадочной страницы и чат-бота, размещённых на ресурсах Заказчика, является Заказчик. Исполнитель эти данные не получает, не хранит и не обрабатывает по поручению Заказчика.</p>
    <p>9.3. Персональные данные самого Заказчика и его представителей Исполнитель обрабатывает в соответствии с <a href="privacy.html">Политикой конфиденциальности</a>.</p>

    <h2>10. Срок действия, расторжение и споры</h2>
    <p>10.1. Договор действует с момента акцепта до полного исполнения обязательств.</p>
    <p>10.2. Любая Сторона вправе расторгнуть Договор, письменно уведомив другую Сторону не менее чем за 10 (десять) дней, с проведением взаиморасчётов по разделу 7.</p>
    <p>10.3. Документы и сообщения, которыми Стороны обмениваются по электронной почте и в мессенджерах по контактам, указанным при заказе, имеют юридическую силу (п. 2 ст. 434 ГК РФ).</p>
    <p>10.4. Споры разрешаются переговорами; претензионный порядок обязателен, срок ответа на претензию — 10 (десять) дней. При недостижении согласия спор передаётся в суд по месту нахождения Ответчика, а споры между предпринимателями и организациями — в арбитражный суд по месту нахождения Исполнителя.</p>
    <p>10.5. Во всём, что не урегулировано офертой, Стороны руководствуются законодательством РФ.</p>

    <h2>11. Реквизиты Исполнителя</h2>
    {req}""".format(ed=EDITION, base=SITE["base"], org=SITE["org"], inn=SITE["inn"], ogrnip=og(", ОГРНИП %s"),
                    req=req(), vat_oferta=TAX["vat_oferta"], receipt=TAX["receipt"]), doc=True)


def p_privacy():
    return page("privacy",
        "Политика конфиденциальности",
        "Политика обработки персональных данных Valora: какие данные, зачем, как долго и как отозвать согласие.",
        """<h1>Политика обработки персональных данных</h1>
    <p class="meta">Редакция от {ed}. Разработана в соответствии с Федеральным законом от 27.07.2006 № 152-ФЗ «О персональных данных».</p>

    <h2>1. Кто обрабатывает данные</h2>
    <p>Оператор — {org}, ИНН {inn}{ogrnip} (далее — Оператор). Связаться по вопросам персональных данных: Telegram {tg}, телефон {phone}.</p>

    <h2>2. Что собирает сайт</h2>
    <p>Сайт не содержит форм, не устанавливает рекламные и аналитические cookie и не подключает счётчики посещений. Шрифты загружаются с того же сервера, что и сайт. Технические журналы веб-сервера (IP-адрес, время запроса, браузер) ведёт хостинг-провайдер для обеспечения работы сайта.</p>
    <p>Оператор получает персональные данные, только когда вы сами обращаетесь к нему — пишете в мессенджер, звоните — или оплачиваете услуги.</p>

    <h2>3. Какие данные и зачем</h2>
    <ul>
      <li><b>Ответ на обращение и консультация:</b> имя, телефон, имя пользователя в мессенджере, содержание переписки.</li>
      <li><b>Заключение и исполнение договора:</b> ФИО, наименование организации или ИП, ИНН, контактные данные, сведения о вашем бизнесе, нужные для работы, доступы к вашему домену, хостингу и аккаунту бота, которые вы выдаёте для оказания услуг.</li>
      <li><b>Приём оплаты и формирование чека:</b> сумма, дата и назначение платежа, адрес электронной почты или телефон для отправки чека.</li>
    </ul>
    <p>Специальные категории персональных данных и биометрические данные не обрабатываются.</p>

    <h2>4. Правовые основания</h2>
    <p>Согласие субъекта персональных данных (п. 1 ч. 1 ст. 6 Закона № 152-ФЗ); заключение и исполнение договора, стороной которого является субъект (п. 5 ч. 1 ст. 6); исполнение обязанностей, возложенных налоговым законодательством (п. 2 ч. 1 ст. 6).</p>

    <h2>5. Платежи</h2>
    <p>Оплата проходит через платёжный сервис ЮKassa (ООО НКО «ЮМани»). Данные банковской карты вводятся на стороне ЮKassa и Оператору не передаются. Оператор получает от ЮKassa только сведения о факте платежа. Сведения о расчётах передаются в ФНС России в порядке, который требует налоговое законодательство.</p>

    <h2>6. Как данные хранятся и защищаются</h2>
    <p>Оператор принимает правовые, организационные и технические меры защиты: доступ к данным есть только у Оператора, учётные записи защищены паролями. Данные не продаются и не передаются третьим лицам, кроме случаев, указанных в разделе 5, и случаев, предусмотренных законом.</p>
    <p>Сроки хранения: переписка, не приведшая к договору, — не более 1 года с последнего сообщения; данные по договору — в течение срока его действия и 5 лет после, как требует налоговое законодательство. По истечении срока данные удаляются.</p>

    <h2>7. Ваши права</h2>
    <p>Вы вправе получить сведения об обработке своих данных, потребовать их уточнения, блокирования или удаления, отозвать согласие и обжаловать действия Оператора в Роскомнадзоре или в суде. Для этого напишите в Telegram {tg}. Ответ — в течение 10 рабочих дней.</p>
    <p>Отзыв согласия не влияет на обработку, необходимую для исполнения уже заключённого договора и требований закона.</p>

    <h2>8. Изменения</h2>
    <p>Оператор может обновлять политику. Действующая редакция всегда опубликована на этой странице.</p>

    {req}""".format(ed=EDITION, org=SITE["org"], inn=SITE["inn"], ogrnip=og(", ОГРНИП %s"), tg=tg_link(),
                    phone=phone_link(), req=req()), doc=True)


def p_consent():
    return page("consent",
        "Согласие на обработку персональных данных",
        "Текст согласия на обработку персональных данных при обращении в Valora.",
        """<h1>Согласие на обработку персональных данных</h1>
    <p class="meta">Редакция от {ed}</p>

    <p>Обращаясь к Оператору по телефону или в мессенджере, а также оплачивая услуги, я свободно, своей волей и в своём интересе даю согласие {org_dat}, ИНН {inn}{ogrnip} (далее — Оператор), на обработку моих персональных данных на следующих условиях.</p>

    <h2>1. Какие данные</h2>
    <p>Имя, фамилия и отчество; номер телефона; адрес электронной почты; имя пользователя в мессенджере; наименование организации или ИП и ИНН; содержание переписки и сведения о моём бизнесе, которые я сообщаю сам.</p>

    <h2>2. Цели</h2>
    <p>Ответ на моё обращение и консультация; подготовка, заключение и исполнение договора; приём оплаты и отправка чека; исполнение обязанностей по налоговому законодательству.</p>

    <h2>3. Действия с данными</h2>
    <p>Сбор, запись, систематизация, накопление, хранение, уточнение, использование, передача в случаях, указанных в <a href="privacy.html">Политике конфиденциальности</a>, блокирование, удаление и уничтожение — с использованием средств автоматизации и без них.</p>

    <h2>4. Срок и отзыв</h2>
    <p>Согласие действует до достижения целей обработки или до его отзыва. Отозвать согласие можно, написав Оператору в Telegram {tg}. После отзыва Оператор прекращает обработку и удаляет данные в течение 10 рабочих дней, кроме данных, хранение которых требуется для исполнения договора или по закону.</p>

    <p>Я подтверждаю, что ознакомлен(а) с <a href="privacy.html">Политикой обработки персональных данных</a>.</p>

    {req}""".format(ed=EDITION, org_dat=SITE["org_dat"], inn=SITE["inn"], ogrnip=og(", ОГРНИП %s"),
                    tg=tg_link(), req=req()), doc=True)


PAGES = {
    "index": p_index, "services": p_services, "how": p_how, "works": p_works,
    "contact": p_contact, "payment": p_payment, "oferta": p_oferta,
    "privacy": p_privacy, "consent": p_consent,
}


def main():
    for slug, fn in PAGES.items():
        html = fn()
        with open(os.path.join(HERE, slug + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(html)
        print("  %s.html" % slug)
    if TODO:
        print("\n⚠ не заполнено в SITE: %s — на странице стоит заглушка, ЮKassa без этого сайт не примет"
              % ", ".join(sorted(set(TODO))))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
