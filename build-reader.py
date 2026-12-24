"""Build the browser edition from the six actual notes. Python 3.9+, no dependencies."""
from html import escape
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent
out = root / 'docs/index.html'
css = (root / 'sprig-scenes.css').read_text(encoding='utf8')
styles = """
*{box-sizing:border-box}
body{margin:0;background:#d8e5e2;color:#103541;font:1rem/1.55 system-ui,sans-serif}
main{max-width:43rem;margin:auto;padding:clamp(.75rem,4vw,2rem)}
a{color:inherit;text-underline-offset:.22em}
a:hover,summary:hover{color:var(--accent)}
:focus-visible{outline:3px solid currentColor;outline-offset:3px}
body{--accent:#a03620;--paper:#fffaf0;--edge:#aec6c0;--ink:#103541}
body:has(#night:checked){background:#091a21;color:#fff1d8;--ink:#fff1d8;--accent:#ffad83;--paper:#142f38;--edge:#42626a;color-scheme:dark}
header,article{background:var(--paper);border:1px solid var(--edge);border-radius:1rem;overflow:hidden}
header,article,footer{padding:clamp(1rem,5vw,2.2rem)}
header{position:relative;padding-top:1.15rem;padding-bottom:1rem}
small,.label{font:700 .74rem/1.55 ui-monospace,monospace;text-transform:uppercase;letter-spacing:.09em;color:var(--accent)}
h1,h2,p{margin:0}
h1,h2{font:normal clamp(2rem,7vw,3.6rem)/1.07 Georgia,serif;letter-spacing:-.045em}
h1{margin:.45rem 0 .7rem}
h2{font-size:clamp(1.85rem,6vw,2.6rem);margin:.3rem 0 1rem}
nav,.tools,.meta{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1rem}
nav{border-top:2px dashed var(--edge);margin-top:1rem;padding-top:.65rem;gap:.25rem .94rem;font-size:.9rem}
nav a{padding:.35rem 0}
@media(max-width:30rem){nav{display:grid;grid-template-columns:repeat(3,1fr);text-align:center}}
.tools{padding:.45rem .35rem;font-weight:600;font-size:.92rem}
label{display:flex;align-items:center;gap:.45rem;cursor:pointer;min-height:2.75rem}
input{width:1.15rem;height:1.15rem;margin:0;accent-color:var(--accent)}
article{margin-bottom:1.25rem;scroll-margin-top:1rem;break-inside:avoid;box-shadow:0 4px 0 var(--edge)}
article:target{border-color:var(--accent)}
article p{font:clamp(1.16rem,3vw,1.44rem)/1.55 Georgia,serif}
.meta{justify-content:space-between}
hr{--sprig-ink:var(--accent)}
body:has(#plain:checked) article.markdown-preview-view hr{background:none;border-top:2px solid currentColor;height:0;color:var(--ink)}
body:has(#plain:checked) article.markdown-preview-view hr::before{display:none}
details{border-top:1px solid var(--edge);margin-top:1.35rem;padding-top:.65rem;font-size:.94rem}
article .meta:last-child{font-size:.9rem;margin-top:.5rem}
summary{cursor:pointer;font-weight:650;padding:.35rem 0}
pre{white-space:pre-wrap;overflow-wrap:anywhere;font-size:.88rem;border-left:3px solid var(--edge);padding-left:.8rem}
footer p{margin:.8rem 0}
footer{padding-top:.75rem}
footer a{font-weight:650}
@media print{body{background:white;color:black}header,article{background:white;box-shadow:none}.tools,nav,details,footer{display:none}}
"""
page = [f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>The return ticket | Six scene breaks for Obsidian | CopySprig</title>
<meta name="description" content="Read a six-scene ferry story, compare illustrated rules with plain lines and see the Markdown behind each Obsidian note.">
<style>{css}
{styles}</style></head>
<body><main id="start">
<header><div class="meta"><small>CopySprig / Sprig Scenes</small></div>
<h1>The return ticket</h1>
<p>One coin buys Mara a trip fifty years into the future. Each scene uses the same three asterisks and a different CSS class.</p>"""]
notes = sorted((root / 'reading-room').glob('0*.md'))
assert len(notes) == 6
links, cards = [], []
for index, note in enumerate(notes, 1):
    text = note.read_text(encoding='utf8').strip()
    found = re.fullmatch(r'---\ncssclasses:\n  - sprig-([a-z]+)\n---\n\n# ([^\n]+)\n\n([^\n]+)\n\n\*\*\*\n\n([^\n]+)', text)
    assert found, note
    style, heading, before, after = map(escape, found.groups())
    assert note.stem == f'{index:02}-{style}' and '.sprig-'+style in css
    name = style.title()
    links.append(f'<a href="#{style}">{name}</a>')
    cards.append(f"""<article id="{style}" class="markdown-preview-view sprig-{style}" aria-labelledby="chapter-{index}">
<div class="meta label"><span>Crossing {index:02} / 06</span><span>{name}</span></div>
<h2 id="chapter-{index}">{heading}</h2>
<p>{before}</p><hr><p>{after}</p>
<details><summary>See the {name} Markdown</summary>
<pre><code>{escape(text)}</code></pre>
</details>
<div class="meta"><a href="https://copysprig.com/css-dividers/#divider={style}.2.auto.light">Edit {name} for the web</a><a href="#start">All designs ↑</a></div></article>""")
page.append('<nav aria-label="Jump to a design">'+' '.join(links)+'</nav></header>')
page.append("""<div class="tools"><label><input type="checkbox" id="night">Dark paper</label>
<label><input type="checkbox" id="plain">Plain rules</label></div>""")
page.extend(cards)
page.append("""<footer><h2>Try it in your vault</h2>
<p>I’m Ariel from CopySprig. I put all six notes and the stylesheet in one <a href="https://github.com/ariel-hi/obsidian-scene-lines/releases/download/v1.1.0/Sprig-Scenes-Reading-Room.zip">free ZIP</a>. Open <strong>Start here.md</strong> in the reading-room folder for setup.</p>
<p><a href="https://copysprig.com/css-dividers/#obsidian">Create a sample note on CopySprig</a></p>
<p>This browser preview uses the actual snippet. Your Obsidian theme may look different. I used AI assistance for the story and code.</p>
<a href="#start">Back to the designs</a> · <a href="https://github.com/ariel-hi/obsidian-scene-lines">Source and license</a>
</footer></main></body></html>""")
data = ('\n'.join(page)+'\n').encode()
if '--check' in sys.argv:
    assert out.read_bytes() == data
else:
    out.parent.mkdir(exist_ok=True)
    out.write_bytes(data)
