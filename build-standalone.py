#!/usr/bin/env python3
"""Bundle the playable game and all assets into one offline HTML file."""
from pathlib import Path
import base64
import re

ROOT = Path(__file__).resolve().parent
html = (ROOT / 'index.html').read_text()
css = (ROOT / 'style.css').read_text()
html = html.replace('<link rel="stylesheet" href="style.css?v=0.07">', '<style>\n' + css + '\n</style>')
for name in ('playlink.js', 'engine.js', 'maps.js', 'atlas.js', 'app.js'):
    code = (ROOT / name).read_text()
    code = re.sub(r'</script', r'<\\/script', code, flags=re.I)
    html = html.replace(f'<script src="{name}?v=0.07"></script>', '<script>\n' + code + '\n</script>')
for name, mime in [('splash.webp', 'image/webp'), ('splash-gothic.webp', 'image/webp'), ('logo.svg', 'image/svg+xml')]:
    data = base64.b64encode((ROOT / 'assets' / name).read_bytes()).decode('ascii')
    html = html.replace('assets/' + name, 'data:' + mime + ';base64,' + data)
out = ROOT.parent / 'Drag-nRule-v0.07.html'
out.write_text(html)
print(f'Built {out.name}: {out.stat().st_size:,} bytes')
