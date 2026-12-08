"""Build index.html from india-drone-startups.md for GitHub Pages.
Run: python3 build.py   (needs the `markdown` package)"""
import markdown, pathlib, re

HERE = pathlib.Path(__file__).parent
src = (HERE / "india-drone-startups.md").read_text()
body = markdown.markdown(src, extensions=["tables"])
body = body.replace("<a href=", '<a target="_blank" rel="noopener" href=')
title = re.search(r"^# (.+)$", src, re.M).group(1)

html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Who builds drones in India: 40+ startups by sector, with city, founders, funding and sources.">
<style>
:root {{ --bg:#fff; --ink:#1a1a1a; --muted:#666; --line:#e5e5e5; --accent:#0a7a3d; --head:#f5f5f5; }}
@media (prefers-color-scheme: dark) {{ :root {{ --bg:#111; --ink:#eee; --muted:#aaa; --line:#333; --accent:#5ad38a; --head:#1c1c1c; }} }}
* {{ box-sizing:border-box }}
body {{ margin:0; background:var(--bg); color:var(--ink); font:16px/1.55 -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }}
main {{ max-width:1100px; margin:0 auto; padding:24px 16px 64px; }}
h1 {{ font-size:1.9rem; line-height:1.2; margin:.2em 0 .3em }}
h2 {{ font-size:1.3rem; margin:2em 0 .4em; padding-top:.6em; border-top:1px solid var(--line) }}
p {{ max-width:70ch }}
em {{ color:var(--muted) }}
a {{ color:var(--accent); text-decoration:none; border-bottom:1px solid transparent }}
a:hover {{ border-bottom-color:currentColor }}
.tbl {{ overflow-x:auto; -webkit-overflow-scrolling:touch; margin:12px -16px; padding:0 16px }}
table {{ border-collapse:collapse; width:100%; min-width:560px; font-size:.92rem }}
th, td {{ text-align:left; vertical-align:top; padding:8px 10px; border-bottom:1px solid var(--line) }}
th {{ background:var(--head); position:sticky; top:0; font-weight:600 }}
td:first-child {{ font-weight:600; white-space:nowrap }}
footer {{ margin-top:48px; color:var(--muted); font-size:.85rem }}
</style>
</head>
<body>
<main>
{body.replace("<table>", '<div class="tbl"><table>').replace("</table>", "</table></div>")}
<footer>Compiled for the Instagram page <a href="https://www.instagram.com/aifunfacts2026/">@aifunfacts2026</a>. Not investment advice. Figures are as of the date at the top; follow each link for the latest.</footer>
</main>
</body>
</html>
"""
(HERE / "index.html").write_text(html)
print("wrote index.html", len(html), "bytes")
