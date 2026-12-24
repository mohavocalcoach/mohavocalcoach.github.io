# 2026-12-23: a related-pages block on every page, pointing at the lesson pages that matter,
# so the pages Google has actually crawled pass links to the ones it has not.
# Runs after gen.py, edits the generated index.html files in place.
import os, re

BASE = "https://mohavocalcoach.github.io"

EN = {
    "voice": [("online-singing-lessons", "online singing lessons"),
              ("online-vocal-coach", "one-to-one online vocal coaching"),
              ("singing-lessons-cairo", "singing lessons in Cairo"),
              ("vocal-coach-cairo", "a vocal coach in Cairo")],
    "piano": [("piano-lessons", "piano lessons"),
              ("online-piano-lessons", "online piano lessons"),
              ("music-theory", "music theory for pianists"),
              ("piano-teacher-cairo", "a piano teacher in Cairo")],
    "oud": [("oud-lessons", "oud lessons"),
            ("online-oud-lessons", "online oud lessons"),
            ("music-theory-for-oud-players", "music theory for oud players"),
            ("oud-teacher-cairo", "an oud teacher in Cairo")],
    "guitar": [("guitar-lessons", "guitar lessons"),
               ("online-guitar-lessons", "online guitar lessons"),
               ("music-theory-for-guitarists", "music theory for guitarists"),
               ("guitar-teacher-cairo", "a guitar teacher in Cairo")],
    "drums": [("drums-lessons", "drum lessons"),
              ("online-drum-lessons", "online drum lessons"),
              ("drums-teacher-cairo", "a drum teacher in Cairo"),
              ("music-theory", "music theory for drummers")],
    "theory": [("music-theory", "music theory lessons"),
               ("online-music-theory-lessons", "online music theory lessons"),
               ("music-theory-for-singers", "music theory for singers"),
               ("ear-training-for-singers", "ear training for singers")],
    "general": [("singing-lessons", "singing lessons"),
                ("piano-lessons", "piano lessons"),
                ("oud-lessons", "oud lessons"),
                ("online-lessons", "all online music lessons")],
}

AR = {
    "voice": [("online-singing-lessons", "دروس غناء أونلاين"),
              ("online-vocal-coach", "مدرب صوت أونلاين"),
              ("singing-lessons-cairo", "دروس غناء في القاهرة"),
              ("online-singing-lessons-for-adults", "دروس غناء أونلاين للبالغين")],
    "piano": [("piano-lessons", "دروس بيانو"),
              ("online-piano-lessons", "دروس بيانو أونلاين"),
              ("music-theory", "نظرية موسيقية"),
              ("piano-teacher-cairo", "مدرّس بيانو في القاهرة")],
    "oud": [("oud-lessons", "دروس عود"),
            ("online-oud-lessons", "دروس عود أونلاين"),
            ("music-theory", "نظرية موسيقية"),
            ("oud-teacher-cairo", "مدرّس عود في القاهرة")],
    "guitar": [("guitar-lessons", "دروس جيتار"),
               ("online-guitar-lessons", "دروس جيتار أونلاين"),
               ("music-theory", "نظرية موسيقية"),
               ("guitar-teacher-cairo", "مدرّس جيتار في القاهرة")],
    "drums": [("drums-lessons", "دروس درامز"),
              ("online-drum-lessons", "دروس درامز أونلاين"),
              ("drums-teacher-cairo", "مدرّس درامز في القاهرة"),
              ("music-theory", "نظرية موسيقية")],
    "theory": [("music-theory", "دروس نظرية موسيقية"),
               ("online-music-theory-lessons", "نظرية موسيقية أونلاين"),
               ("ear-training-for-singers", "تدريب الأذن للمغنين"),
               ("maqam-basics-for-beginners", "أساسيات المقامات")],
    "general": [("singing-lessons", "دروس غناء"),
                ("piano-lessons", "دروس بيانو"),
                ("oud-lessons", "دروس عود"),
                ("online-lessons", "كل الدروس أونلاين")],
}

HEAD = {"en": "Start here", "ar": "ابدأ من هنا"}


def topic(slug):
    s = slug.lower()
    if any(k in s for k in ("sing", "vocal", "voice", "choir", "opera", "jazz", "pop-", "soul", "classical", "musical-theatre", "tarab", "mawwal", "diction", "solfege", "sight-singing", "pitch", "vibrato", "belt")):
        return "voice"
    if "piano" in s:
        return "piano"
    if "oud" in s or "maqam" in s or "taqsim" in s or "rast" in s or "bayati" in s or "segah" in s or "hijaz" in s or "nahawand" in s:
        return "oud"
    if "guitar" in s:
        return "guitar"
    if "drum" in s:
        return "drums"
    if any(k in s for k in ("theory", "ear-training", "intervals", "rhythm", "metronome", "read-music", "reading-sheet", "chord")):
        return "theory"
    return "general"


def block(slug, lang):
    table = AR if lang == "ar" else EN
    items = table[topic(slug)]
    lis = []
    for target, label in items:
        if target == slug:
            continue
        href = "%s/%s%s/" % (BASE, "ar/" if lang == "ar" else "", target)
        lis.append('<li><a href="%s">%s</a></li>' % (href, label))
    if not lis:
        return ""
    return '<section class="rel"><h2>%s</h2><ul class="grid">%s</ul></section>' % (HEAD[lang], "".join(lis))


def main():
    changed = 0
    for root, dirs, files in os.walk("."):
        if ".git" in root or "_site" in root:
            continue
        if "index.html" not in files:
            continue
        path = os.path.join(root, "index.html")
        rel = root[2:].strip("/")
        lang = "ar" if (rel == "ar" or rel.startswith("ar/")) else "en"
        slug = rel[3:] if rel.startswith("ar/") else rel
        html = open(path, encoding="utf-8").read()
        if 'class="rel"' in html or "</main>" not in html:
            continue
        b = block(slug, lang)
        if not b:
            continue
        html = html.replace("</main>", b + "</main>", 1)
        open(path, "w", encoding="utf-8").write(html)
        changed += 1
    print("related blocks added:", changed)


main()
