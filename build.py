# 2026-12-28: build entry point.
#
# gen.py is a single 369 KB file that generates every page. The academy needs two small
# hooks inside it:
#   1. run gen14.py just before the page-writing loop, so the academy pages are built by
#      the same template as every other page (head, hreflang, canonical, schema, shell)
#      and land in sitemap.xml, which gen6.py then splits per language;
#   2. let page() accept a body that is already HTML (a string) as well as the usual list
#      of plain-text paragraphs it escapes.
#
# Rather than hand-edit a 369 KB file, the two hooks are applied here, in memory, and the
# file on disk is left exactly as it is. If an anchor ever stops matching, the build stops
# instead of producing a site with the academy silently missing.
import io, sys

PATCHES = [
    ('    ps="".join(f"<p>{html.escape(x)}</p>" for x in body)',
     '    ps=body if isinstance(body,str) else "".join(f"<p>{html.escape(x)}</p>" for x in body)'),
    ('slugs=["index"]+list(P)',
     'exec(open("gen14.py",encoding="utf-8").read())\nslugs=["index"]+list(P)'),
    # 2026-12-31: gen15.py runs in the same namespace, right after gen14.py, so its city pages
    # are in P before the page-writing loop and land in sitemap.xml. It also writes the icons
    # the crawler keeps probing and extends the contact page.
    ('exec(open("gen14.py",encoding="utf-8").read())\nslugs=["index"]+list(P)',
     'exec(open("gen14.py",encoding="utf-8").read())\nexec(open("gen15.py",encoding="utf-8").read())\nslugs=["index"]+list(P)'),
    # Contact page, 2026-12-29: the "every day, online" claim goes (it is stripped
    # everywhere else), and the phone number appears in text, next to the WhatsApp button,
    # so the WhatsApp route is not just an unlabelled button beside an email address.
    ('"Lessons are available every day, online."],',
     '"To message or call instead: +20 120 332 3162 (WhatsApp on the same number)."],'),
    ('"الدروس متاحة كل يوم أونلاين."]),',
     '"ولو تحب تراسل أو تتصل: +20 120 332 3162 (واتساب على نفس الرقم)."]),'),
    # 2026-12-31: entity relationships for AI search. The Person node already carries alumniOf and
    # sameAs; it now names what he teaches (knowsAbout) and what he does for a living (hasOccupation,
    # located in Cairo), and sameAs gains the two YouTube channels so the site, the channels and the
    # Facebook page resolve to one entity instead of three.
    ('"sameAs":SAME,"email":EMAIL,"alumniOf"',
     '"sameAs":SAME,"email":EMAIL,"knowsAbout":["Vocal pedagogy","Singing technique","Arabic singing","Maqam","Oud","Piano","Music theory","Ear training","Speaking voice","Voice over"],"hasOccupation":{"@type":"Occupation","name":"Vocal coach and music teacher","occupationLocation":{"@type":"City","name":"Cairo"}},"alumniOf"'),
    ('https://findmytutoruae.com/tutors/873"]',
     'https://findmytutoruae.com/tutors/873","https://www.youtube.com/@TheMusicRoomEG","https://www.youtube.com/@MohaVocalCoach"]'),
]

src = io.open("gen.py", encoding="utf-8").read()
for old, new in PATCHES:
    if new in src:
        continue
    if old not in src:
        sys.exit("build.py: anchor not found in gen.py, refusing to build: " + old[:70])
    src = src.replace(old, new, 1)

g = {"__name__": "__main__", "__file__": "gen.py"}
exec(compile(src, "gen.py", "exec"), g)
