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
