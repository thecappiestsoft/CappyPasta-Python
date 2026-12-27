#!/usr/bin/env python3
"""Bundle the whole app into ONE self-contained HTML file: dist/cappypasta.html
(useful for sharing as a single file or hosting where only one file is allowed).

Usage: python3 tools/build.py && python3 tools/bundle.py
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

def read(rel):
    return open(os.path.join(ROOT, rel), encoding='utf-8').read()

import base64
html = html.replace('href="icon.svg"', 'href="data:image/svg+xml;base64,' + base64.b64encode(read('icon.svg').encode('utf-8')).decode('ascii') + '"')
# kroje pisma jako data:, żeby jeden plik działał bez sieci
def kroje(css):
    return re.sub(r'url\((?:\.\./)?(fonts/[\w.-]+\.woff2)\)', lambda m: 'url(data:font/woff2;base64,' + base64.b64encode(open(os.path.join(ROOT, m.group(1)), 'rb').read()).decode('ascii') + ')', css)
html = re.sub(r'<link rel="stylesheet" href="([^"?]+)(?:\?[^"]*)?">', lambda m: '<style>\n' + kroje(read(m.group(1))) + '\n</style>', html)
html = re.sub(r'<script src="([^"?]+)(?:\?[^"]*)?"></script>', lambda m: '<script>\n' + read(m.group(1)).replace('</script', '<\\/script') + '\n</script>', html)

os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
out = os.path.join(ROOT, 'dist', 'cappypasta.html')
open(out, 'w', encoding='utf-8').write(html)
print('written', os.path.relpath(out, ROOT), f'{len(html) // 1024} KB')
