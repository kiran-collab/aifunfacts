"""Build index.html: one page, one collapsible section per domain file in topics/.

Each topics/<slug>.md starts with `# <Domain title>` and an optional italic
one-line description; the rest is the section body. Files render in the order
listed in ORDER, then any others alphabetically.

Run: python3 build.py   (needs the `markdown` package)"""
import markdown, pathlib, re, html as H

HERE = pathlib.Path(__file__).parent
PAGE_TITLE = "India Startups"
INTRO = "The companies behind the reels on @aifunfacts2026, by domain. Open a domain to see who builds what, where, and one fact that shows their scale. Tap a company name for the source."
ORDER = ["drone-startups"]

def render_topic(path):
    src = path.read_text()
    title = re.search(r"^# (.+)$", src, re.M).group(1)
    body_md = re.sub(r"^# .+\n", "", src, count=1).lstrip()
    desc = ""
    m = re.match(r"\*(.+?)\*\n", body_md)
    if m:
        desc, body_md = m.group(1), body_md[m.end():]
    body = markdown.markdown(body_md, extensions=["tables"])
    body = body.replace("<a href=", '<a target="_blank" rel="noopener" href=')
    body = body.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")
    body = body.replace("<h2>", "<h3>").replace("</h2>", "</h3>")
    return f"""<details id="{path.stem}">
<summary><span class="t">{H.escape(title)}</span><span class="d">{H.escape(desc)}</span></summary>
<div class="body">
{body}
</div>
</details>"""

files = sorted((HERE / "topics").glob("*.md"), key=lambda p: (ORDER.index(p.stem) if p.stem in ORDER else len(ORDER), p.stem))
sections = "\n".join(render_topic(p) for p in files)

page = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{PAGE_TITLE}</title>
<meta name="description" content="Indian deep-tech startups by domain: drones, space, AI and more. Companion page to the @aifunfacts2026 reels.">
<style>
:root {{ --bg:#fff; --ink:#1a1a1a; --muted:#666; --line:#e5e5e5; --accent:#0a7a3d; --head:#f5f5f5; --card:#fafafa; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#111; --ink:#eee; --muted:#aaa; --line:#333; --accent:#5ad38a; --head:#1c1c1c; --card:#181818; }} }}
* {{ box-sizing:border-box }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
main {{ max-width:1000px; margin:0 auto; padding:28px 16px 64px; }}
h1 {{ font-size:2rem; line-height:1.15; margin:0 0 .3em }}
.intro {{ color:var(--muted); max-width:62ch; margin:0 0 24px }}
details {{ border:1px solid var(--line); border-radius:12px; background:var(--card); margin:12px 0; overflow:hidden }}
summary {{ list-style:none; cursor:pointer; padding:16px 18px; display:flex; flex-wrap:wrap; align-items:baseline; gap:4px 14px; }}
summary::-webkit-details-marker {{ display:none }}
summary::before {{ content:"▸"; color:var(--accent); font-size:1.1rem; width:1em; }}
details[open] summary::before {{ content:"▾" }}
summary .t {{ font-size:1.25rem; font-weight:700 }}
summary .d {{ color:var(--muted); font-size:.95rem; flex-basis:100%; padding-left:1.6em }}
.body {{ padding:0 18px 18px }}
h3 {{ font-size:1.05rem; margin:1.4em 0 .4em }}
p {{ max-width:70ch }}
em {{ color:var(--muted) }}
a {{ color:var(--accent); text-decoration:none; border-bottom:1px solid transparent }}
a:hover {{ border-bottom-color:currentColor }}
.tbl {{ overflow-x:auto; -webkit-overflow-scrolling:touch; margin:8px -18px; padding:0 18px }}
table {{ border-collapse:collapse; width:100%; min-width:560px; font-size:.92rem }}
th, td {{ text-align:left; vertical-align:top; padding:8px 10px; border-bottom:1px solid var(--line) }}
th {{ background:var(--head); font-weight:600 }}
td:first-child {{ font-weight:600; white-space:nowrap }}
footer {{ margin-top:40px; color:var(--muted); font-size:.85rem }}
</style>
</head>
<body>
<main>
<h1>{PAGE_TITLE}</h1>
<p class="intro">{INTRO}</p>
{sections}
<footer>Companion page to <a href="https://www.instagram.com/aifunfacts2026/">@aifunfacts2026</a>. Not investment advice. Spot an error or a missing company? Message the page.</footer>
</main>
<script>
// Open the domain named in the URL hash, e.g. /#drone-startups
const h = location.hash.slice(1); const el = h && document.getElementById(h);
if (el) {{ el.open = true; el.scrollIntoView(); }}
</script>
</body>
</html>
"""
(HERE / "index.html").write_text(page)
print(f"wrote index.html with {len(files)} domain(s): {', '.join(p.stem for p in files)}")
