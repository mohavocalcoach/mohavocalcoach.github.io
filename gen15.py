# 2026-12-31: Batch 172 - the 404s Google still spends crawl budget on, a fuller contact
# page, and six Gulf city pages.
#
# Why this file exists rather than another genNN.py: build.py execs it at the same point it
# execs gen14.py, so everything here sees P, url(), BODYEXTRA, _HW2 and the html helpers
# already defined by gen.py / gen14.py, and anything added to P before the page-writing loop
# lands in sitemap.xml (gen6.py splits it per language) exactly like every other page.
#
# 1. ICONS. Crawl stats (31 Dec) still show a 12% 404 share. /favicon.ico exists, but
#    /apple-touch-icon.png, /apple-touch-icon-precomposed.png, /favicon-32x32.png and
#    /site.webmanifest are probed and 404. They are written here from the same 16x16 motif
#    as the .ico, scaled up, with no image library: a plain zlib+struct PNG encoder, so the
#    build does not depend on Pillow for these.
# 2. CONTACT. The page carried two paragraphs (442 words). It now says what to send, how a
#    lesson runs, and what happens after you write, without inventing prices or response
#    times.
# 3. GULF CITIES. Arabic autocomplete puts city names in the query (مدرس عود الرياض,
#    مدرب صوت بالكويت, مدرس بيانو جدة) while the site only had country pages. Six city
#    pages, Arabic and English, each written for that city rather than copied between them.
import zlib as _z15, struct as _s15, atexit as _ae15, html as _h15

# ---------------------------------------------------------------- icons

_ICON_GRID = 16


def _icon_pixel(x, y, size):
    # the same mark as the 16x16 .ico: a light bar on a dark field
    sx = x * _ICON_GRID // size
    sy = y * _ICON_GRID // size
    if 5 <= sx <= 10 and 3 <= sy <= 11:
        return (238, 242, 255)
    return (18, 24, 43)


def _png(size):
    rows = []
    for y in range(size):
        row = bytearray()
        for x in range(size):
            row.extend(_icon_pixel(x, y, size))
        rows.append(bytes(row))
    raw = b"".join(b"\x00" + r for r in rows)

    def chunk(tag, data):
        return (_s15.pack(">I", len(data)) + tag + data
                + _s15.pack(">I", _z15.crc32(tag + data) & 0xFFFFFFFF))

    ihdr = _s15.pack(">IIBBBBB", size, size, 8, 2, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr)
            + chunk(b"IDAT", _z15.compress(raw, 9)) + chunk(b"IEND", b""))


_MANIFEST = """{
  "name": "Moha Vocal Coach",
  "short_name": "Moha Vocal Coach",
  "start_url": "/",
  "display": "browser",
  "background_color": "#12182b",
  "theme_color": "#12182b",
  "icons": [
    {"src": "/favicon-32x32.png", "sizes": "32x32", "type": "image/png"},
    {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"}
  ]
}
"""


def _write_icons():
    try:
        open("apple-touch-icon.png", "wb").write(_png(180))
    except Exception:
        pass
    try:
        open("apple-touch-icon-precomposed.png", "wb").write(_png(180))
    except Exception:
        pass
    try:
        open("favicon-32x32.png", "wb").write(_png(32))
    except Exception:
        pass
    try:
        open("site.webmanifest", "w", encoding="utf-8").write(_MANIFEST)
    except Exception:
        pass


_ae15.register(_write_icons)


# ---------------------------------------------------------------- head links for the new files

_prev15 = _HW2.write


class _Cap15:
    def __init__(self):
        self.buf = None

    def write(self, t):
        self.buf = t
        return len(t) if isinstance(t, str) else 0

    def __getattr__(self, n):
        return lambda *a, **k: None


_ICON_LINKS = ('<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">'
               '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">'
               '<link rel="manifest" href="/site.webmanifest">')


def _write15(s, t):
    if not isinstance(t, str) or "<main" not in t:
        return _prev15(s, t)
    cap = _Cap15()
    orig = s.f
    s.f = cap
    try:
        _prev15(s, t)
    finally:
        s.f = orig
    out = cap.buf if isinstance(cap.buf, str) else t
    if 'rel="manifest"' not in out:
        anchor = '<link rel="apple-touch-icon" href="/favicon.ico">'
        if anchor in out:
            out = out.replace(anchor, anchor + _ICON_LINKS, 1)
        else:
            out = out.replace('<meta charset="utf-8">',
                              '<meta charset="utf-8">' + _ICON_LINKS, 1)
    return s.f.write(out)


_HW2.write = _write15


# ---------------------------------------------------------------- small html helpers

def _p15(text):
    return "<p>" + text + "</p>"


def _h2_15(text):
    return "<h2>" + text + "</h2>"


def _ul15(items):
    return '<ul class="ac-list">' + "".join("<li>" + i + "</li>" for i in items) + "</ul>"


# ---------------------------------------------------------------- contact page

_CONTACT_EXTRA = {
    "en": (
        _h2_15("What to send in the first message")
        + _p15("Four lines are enough: what you want to work on (singing, oud, piano, guitar, drums or theory), "
               "how long you have been doing it, what you would like to be able to do in three months, and the "
               "city you are in. The city matters because lesson times are agreed in your local time.")
        + _h2_15("How a lesson runs")
        + _p15("Lessons are one-to-one on a video call, in Arabic or English. You need headphones, a room where you "
               "can sing or play at full voice, and the instrument if the lesson is oud, piano, guitar or drums. "
               "For singing, a backing track you can play from your phone is enough; a microphone is not required.")
        + _p15("A lesson is a working session rather than a lecture. You sing or play, he listens, and the correction "
               "is made in the room and repeated until it holds. Between lessons you leave with something specific "
               "to practise, not a list of exercises.")
        + _h2_15("What happens after you write")
        + _ul15([
            "He replies with the times that are free in your local time.",
            "You pick one and the video call link is sent before the lesson.",
            "Payment is arranged directly with him when the lesson is booked. Nothing is charged on this site.",
            "If you are not sure whether lessons are the right step, say so in the message and ask what he would "
            "recommend for your level.",
        ])
        + _h2_15("Online and in person")
        + _p15("Online lessons run worldwide. In-person lessons are in Cairo only, in New Cairo and at the academies "
               "he teaches at. There is no studio or branch outside Egypt, and no lesson is offered in your city "
               "in person.")
        + _h2_15("Students preparing for an exam")
        + _p15("If you are working towards a graded exam (ABRSM, Trinity, a school assessment or an audition), bring "
               "the syllabus and the pieces to the first lesson. The lessons are then built around what is actually "
               "marked rather than around general practice.")
    ),
    "ar": (
        _h2_15("تبعت إيه في أول رسالة")
        + _p15("أربع سطور تكفي: عايز تشتغل على إيه (غنا، عود، بيانو، جيتار، درامز أو نظرية)، وبقالك قد إيه بتشتغل "
               "عليه، وعايز تقدر تعمل إيه بعد تلات شهور، وإنت في أنهي مدينة. المدينة مهمة لأن المواعيد بتتفق "
               "بتوقيتك المحلي.")
        + _h2_15("الدرس بيمشي إزاي")
        + _p15("الدروس فردية على مكالمة فيديو، بالعربي أو الإنجليزي. محتاج هيدفون، وأودة تقدر تغني أو تعزف فيها "
               "بصوتك الكامل، والآلة لو الدرس عود أو بيانو أو جيتار أو درامز. وفي الغنا، بلاي باك تشغّله من "
               "موبايلك يكفي، ومش لازم مايك.")
        + _p15("الدرس شغل مش محاضرة. إنت بتغني أو بتعزف، وهو بيسمع، والتصحيح بيحصل في الدرس وبيتكرر لحد ما "
               "يثبت. وبتطلع من الدرس بحاجة محددة تتمرن عليها، مش بقايمة تمارين.")
        + _h2_15("بيحصل إيه بعد ما تبعت")
        + _ul15([
            "بيرد عليك بالمواعيد الفاضية بتوقيتك المحلي.",
            "تختار ميعاد، ولينك المكالمة بيتبعت قبل الدرس.",
            "الدفع بيتظبط معاه على طول وقت الحجز. مفيش أي حاجة بتتدفع على الموقع ده.",
            "ولو مش متأكد إن الدروس هي الخطوة الصح، قول كده في الرسالة واسأله ينصحك بإيه لمستواك.",
        ])
        + _h2_15("أونلاين وحضوري")
        + _p15("الدروس الأونلاين بتيجي من أي مكان في العالم. الدروس الحضورية في القاهرة بس، في التجمع وفي "
               "الأكاديميات اللي بيدرّس فيها. مفيش استوديو أو فرع برّه مصر، ومفيش دروس حضورية في مدينتك.")
        + _h2_15("الطلبة اللي بيستعدوا لامتحان")
        + _p15("لو بتستعد لامتحان بمستويات (ABRSM أو Trinity أو تقييم مدرسة أو اختبار أداء)، هات المنهج والقطع "
               "في أول درس. الدروس بعد كده بتتبني على اللي بيتقيّم فعلاً مش على تمرين عام.")
    ),
}

# One P entry holds both languages: 6 is the English body, 7 the Arabic one.
_contact = list(P["contact"])
for _i15, _lang in ((6, "en"), (7, "ar")):
    _body = _contact[_i15]
    if isinstance(_body, str):
        _head = _body
    else:
        _head = "".join("<p>" + _h15.escape(x) + "</p>" for x in _body)
    _contact[_i15] = _head + _CONTACT_EXTRA[_lang]
P["contact"] = _contact


# ---------------------------------------------------------------- Gulf city pages

_CITIES = [
    dict(slug="riyadh", en="Riyadh", ar="الرياض", tz="UTC+3",
         en_local=("Riyadh is where most of the Arabic-language oud and vocal enquiries come from, and the lessons "
                   "here are built for that: Arabic singing and maqam work, oud from the first position, and piano "
                   "for students who want theory alongside it. Lessons are in Arabic by default, in English if you "
                   "prefer."),
         ar_local=("الرياض أكتر مدينة بيجي منها طلبات العود والغنا العربي، والدروس هنا مبنية على كده: غنا عربي وشغل "
                   "مقامات، وعود من الوضع الأول، وبيانو للي عايز نظرية معاه. الدروس بالعربي في الأصل، وبالإنجليزي "
                   "لو تحب.")),
    dict(slug="jeddah", en="Jeddah", ar="جدة", tz="UTC+3",
         en_local=("Students in Jeddah usually come for two different things: Arabic singing with a strong "
                   "improvisational side, and oud played alongside a singer. Both are taught the same way online, "
                   "with the repertoire you actually want to sing rather than a fixed list."),
         ar_local=("الطلبة في جدة بيجوا لحاجتين مختلفين في الغالب: غنا عربي فيه ارتجال كتير، وعود بيتعزف مع مغني. "
                   "الاتنين بيتدرّسوا بنفس الطريقة أونلاين، بالريبرتوار اللي إنت عايز تغنيه مش بقايمة ثابتة.")),
    dict(slug="kuwait-city", en="Kuwait City", ar="مدينة الكويت", tz="UTC+3",
         en_local=("Kuwait has a long oud tradition and the lessons reflect it: the instrument is taught as a "
                   "solo voice first, with taqsim and ornamentation worked on from the beginner level rather than "
                   "saved for later."),
         ar_local=("الكويت فيها تقليد عود قديم، والدروس بتعكس ده: الآلة بتتدرس كصوت منفرد من الأول، والتقسيم "
                   "والزخرفة بيتشتغل عليهم من مستوى المبتدئ مش بيتأجلوا لآخر.")),
    dict(slug="doha", en="Doha", ar="الدوحة", tz="UTC+3",
         en_local=("Doha enquiries are mostly families: a child starting piano or oud, and a parent who wants to "
                   "know what progress looks like. Lessons for children are 30 or 45 minutes, and a short note "
                   "goes to the parent after each one saying what was worked on and what to practise."),
         ar_local=("طلبات الدوحة أغلبها عائلات: طفل بيبدأ بيانو أو عود، وأب أو أم عايزين يعرفوا التقدم شكله إيه. "
                   "دروس الأطفال ٣٠ أو ٤٥ دقيقة، وبيروح للأهل ملاحظة قصيرة بعد كل درس فيها اللي اتشتغل عليه "
                   "واللي يتمرن عليه.")),
    dict(slug="abu-dhabi", en="Abu Dhabi", ar="أبوظبي", tz="UTC+4",
         en_local=("In Abu Dhabi the lessons often run alongside school music: a graded exam, a school concert, or "
                   "a choir part that needs the voice to hold its line. Bring the syllabus or the part and the "
                   "lesson is built around the date you have to be ready for."),
         ar_local=("في أبوظبي الدروس بتمشي كتير جنب موسيقى المدرسة: امتحان بمستويات، أو حفلة مدرسة، أو دور في "
                   "كورال محتاج الصوت يثبت خطه. هات المنهج أو الدور والدرس بيتبني على التاريخ اللي لازم تكون "
                   "جاهز فيه.")),
    dict(slug="dubai", en="Dubai", ar="دبي", tz="UTC+4",
         en_local=("Dubai is the most English-first of the six: professionals taking evening lessons after work, "
                   "and singers preparing for a performance or a recording rather than an exam. Times are agreed "
                   "in Gulf time and the lesson can be English only if that is easier."),
         ar_local=("دبي أكتر واحدة بتشتغل بالإنجليزي من الستة: محترفين بياخدوا دروس بالليل بعد الشغل، ومغنيين "
                   "بيستعدوا لحفلة أو تسجيل مش لامتحان. المواعيد بتتفق بتوقيت الخليج، والدرس ممكن يكون إنجليزي "
                   "بس لو ده أسهل.")),
]

_CITY_SUBJECTS_EN = ("Singing and vocal coaching, oud, piano, guitar, drums and music theory. Beginners are "
                     "welcome, and so are students who have been playing for years and want the basics checked "
                     "properly.")
_CITY_SUBJECTS_AR = ("غنا وتدريب صوتي، وعود، وبيانو، وجيتار، ودرامز، ونظرية موسيقية. المبتدئين مرحّب بيهم، "
                     "وكذلك اللي بقالهم سنين بيعزفوا وعايزين الأساسيات تتراجع صح.")


def _city_body(city, lang):
    if lang == "en":
        c, tz = city["en"], city["tz"]
        parts = [
            _h2_15("Music lessons for students in " + c),
            _p15("One-to-one lessons with Mohamed Nasser, live over a video call. Everything is online: there is no "
                 "studio, branch or home visit in " + c + ", and nothing is taught in person there."),
            _p15(city["en_local"]),
            _h2_15("What you can study"),
            _p15(_CITY_SUBJECTS_EN),
            _h2_15("Times"),
            _p15(c + " is on " + tz + " all year. Lesson times are agreed in your local time, so the difference "
                 "with Cairo never has to be worked out on your side. Evenings are usually the first to go."),
            _h2_15("What a lesson needs"),
            _ul15([
                "A phone, tablet or laptop with a camera, and a connection steady enough for video.",
                "Headphones, so the backing track does not leak into the microphone.",
                "A room where you can sing or play at full voice without disturbing anyone.",
                "Your instrument, if the lesson is oud, piano, guitar or drums. A keyboard app is enough to start "
                "theory work.",
            ]),
            _h2_15("Who it suits"),
            _p15("Children from about seven, teenagers preparing for a school performance, adults starting from "
                 "nothing, and singers or players who already work and want a second pair of ears on what they do. "
                 "The lesson is in Arabic or English, whichever you prefer."),
            _h2_15("How to start"),
            _p15('Message on <a href="https://wa.me/201203323162">WhatsApp (+20 120 332 3162)</a> or email '
                 '<a href="mailto:mmohanaser@gmail.com">mmohanaser@gmail.com</a> with what you want to work on, your '
                 'level, and the city you are in. Rates and free times are confirmed in that reply. The '
                 '<a href="' + url("contact", "en") + '">contact page</a> explains what to include, and the '
                 '<a href="' + url("online-music-lessons-saudi-arabia" if c in ("Riyadh", "Jeddah") else
                                   ("online-music-lessons-uae" if c in ("Dubai", "Abu Dhabi") else
                                    ("online-music-lessons-kuwait" if c == "Kuwait City" else
                                     "online-music-lessons-qatar")), "en") + '">country page</a> covers the rest.'),
        ]
        return "".join(parts)
    c, tz = city["ar"], city["tz"]
    parts = [
        _h2_15("دروس موسيقى للطلبة في " + c),
        _p15("دروس فردية مع محمد ناصر، مباشرة على مكالمة فيديو. كل حاجة أونلاين: مفيش استوديو ولا فرع ولا زيارة "
             "بيت في " + c + "، ومفيش تدريس حضوري هناك."),
        _p15(city["ar_local"]),
        _h2_15("تدرس إيه"),
        _p15(_CITY_SUBJECTS_AR),
        _h2_15("المواعيد"),
        _p15(c + " على توقيت " + tz + " طول السنة. المواعيد بتتفق بتوقيتك المحلي، فمش هتحتاج تحسب الفرق مع "
             "القاهرة. وفترات المسا بتخلص الأول عادة."),
        _h2_15("الدرس محتاج إيه"),
        _ul15([
            "موبايل أو تابلت أو لابتوب بكاميرا، ونت ثابت يكفي للفيديو.",
            "هيدفون، عشان البلاي باك ميدخلش في المايك.",
            "أودة تقدر تغني أو تعزف فيها بصوتك الكامل من غير ما تزعج حد.",
            "الآلة بتاعتك لو الدرس عود أو بيانو أو جيتار أو درامز. وأبلكيشن كيبورد يكفي للبدء في النظرية.",
        ]),
        _h2_15("لمين"),
        _p15("أطفال من حوالي سبع سنين، ومراهقين بيستعدوا لحفلة مدرسة، وكبار بيبدأوا من الصفر، ومغنيين أو عازفين "
             "بيشتغلوا فعلاً وعايزين ودن تانية تسمع اللي بيعملوه. والدرس بالعربي أو الإنجليزي، اللي تحبه."),
        _h2_15("تبدأ إزاي"),
        _p15('ابعت على <a href="https://wa.me/201203323162">واتساب (+20 120 332 3162)</a> أو إيميل '
             '<a href="mailto:mmohanaser@gmail.com">mmohanaser@gmail.com</a> وفيه عايز تشتغل على إيه، ومستواك، '
             'والمدينة اللي إنت فيها. السعر والمواعيد الفاضية بيتأكدوا في نفس الرد. و<a href="' +
             url("contact", "ar") + '">صفحة التواصل</a> فيها تفاصيل أكتر عن اللي تبعته، و<a href="' +
             url("online-music-lessons-saudi-arabia" if c in ("الرياض", "جدة") else
                 ("online-music-lessons-uae" if c in ("دبي", "أبوظبي") else
                  ("online-music-lessons-kuwait" if c == "مدينة الكويت" else
                   "online-music-lessons-qatar")), "ar") + '">صفحة البلد</a> فيها الباقي.'),
    ]
    return "".join(parts)


_CITY_COUNT = 0
for _city in _CITIES:
    _slug = "online-music-lessons-" + _city["slug"]
    P[_slug] = [
        "Online Music Lessons in " + _city["en"] + " | Singing, Oud and Piano",
        "دروس موسيقى أونلاين في " + _city["ar"] + " | غنا وعود وبيانو",
        "Online music lessons for students in " + _city["en"],
        "دروس موسيقى أونلاين للطلبة في " + _city["ar"],
        ("One-to-one online lessons in singing, oud, piano, guitar, drums and theory for students in " +
         _city["en"] + ", in Arabic or English. Times agreed in " + _city["tz"] + "."),
        ("دروس فردية أونلاين في الغنا والعود والبيانو والجيتار والدرامز والنظرية للطلبة في " + _city["ar"] +
         "، بالعربي أو الإنجليزي. المواعيد بتتفق على توقيت " + _city["tz"] + "."),
        _city_body(_city, "en"),
        _city_body(_city, "ar"),
    ]
    _CITY_COUNT += 1

# A city page is only worth having if something links to it. Each country page gains one line
# pointing at the cities inside it, in the same style as BODYEXTRA.
_CITY_LINKS = {
    ("online-music-lessons-saudi-arabia", "en"): (
        '<p>Lessons for students in <a href="%s">Riyadh</a> and <a href="%s">Jeddah</a> have their own pages, '
        'with the times and what each city usually asks for.</p>'
        % (url("online-music-lessons-riyadh", "en"), url("online-music-lessons-jeddah", "en"))),
    ("online-music-lessons-saudi-arabia", "ar"): (
        '<p>وللطلبة في <a href="%s">الرياض</a> و<a href="%s">جدة</a> صفحتين خاصين فيهم المواعيد وأكتر حاجة '
        'بتتطلب في كل مدينة.</p>'
        % (url("online-music-lessons-riyadh", "ar"), url("online-music-lessons-jeddah", "ar"))),
    ("online-music-lessons-uae", "en"): (
        '<p>Students in <a href="%s">Dubai</a> and <a href="%s">Abu Dhabi</a> have their own pages.</p>'
        % (url("online-music-lessons-dubai", "en"), url("online-music-lessons-abu-dhabi", "en"))),
    ("online-music-lessons-uae", "ar"): (
        '<p>وللطلبة في <a href="%s">دبي</a> و<a href="%s">أبوظبي</a> صفحتين خاصين.</p>'
        % (url("online-music-lessons-dubai", "ar"), url("online-music-lessons-abu-dhabi", "ar"))),
    ("online-music-lessons-kuwait", "en"): (
        '<p>For students in Kuwait City there is a <a href="%s">dedicated page</a>.</p>'
        % url("online-music-lessons-kuwait-city", "en")),
    ("online-music-lessons-kuwait", "ar"): (
        '<p>وللطلبة في مدينة الكويت <a href="%s">صفحة مخصصة</a>.</p>'
        % url("online-music-lessons-kuwait-city", "ar")),
    ("online-music-lessons-qatar", "en"): (
        '<p>For students in Doha there is a <a href="%s">dedicated page</a>.</p>'
        % url("online-music-lessons-doha", "en")),
    ("online-music-lessons-qatar", "ar"): (
        '<p>وللطلبة في الدوحة <a href="%s">صفحة مخصصة</a>.</p>'
        % url("online-music-lessons-doha", "ar")),
}

for _key, _link in _CITY_LINKS.items():
    if _key[0] in P:
        BODYEXTRA[_key] = BODYEXTRA.get(_key, "") + _link

print("gen15: %d city pages staged, icons and contact page updated" % _CITY_COUNT)
