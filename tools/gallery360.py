# -*- coding: utf-8 -*-
"""Add 360w candidates to the gallery photos and size them for 2 columns on phones."""
import re, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
GAL = ROOT / 'gallery.html'
h = GAL.read_text(encoding='utf-8')
h = re.sub(r'srcset="assets/img/([a-z]+)-480\.webp 480w, assets/img/\1-960\.webp 960w"',
           lambda m: f'srcset="assets/img/{m.group(1)}-360.webp 360w, assets/img/{m.group(1)}-480.webp 480w, assets/img/{m.group(1)}-960.webp 960w"', h)
h = h.replace('sizes="(min-width:48rem) 21vw, 44vw"', 'sizes="(min-width:48rem) 21vw, 42vw"')
GAL.write_text(h, encoding='utf-8')
print('gallery 360 ok')
