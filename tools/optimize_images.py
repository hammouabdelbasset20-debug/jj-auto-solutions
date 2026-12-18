# -*- coding: utf-8 -*-
"""One-shot image slimming for JJ Auto Solutions.

Reads the largest existing WebP for each photo, re-encodes the variants used
by the pages at quality 62/64 (hero keeps 1440, everything else stops at 960,
service thumbnails get a 320 wide copy, gallery photos get 360) and deletes
photos no page uses. A marker file assets/img/.v4 makes later builds a no-op.
"""
import pathlib
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / 'assets' / 'img'
MARKER = IMG / '.v4'

JOBS = {
    'hero': ([480, 960, 1440], 1440),
    'band': ([480, 960], 1440),
    'engine': ([320, 480, 960], 960),
    'brakes': ([320, 480, 960], 960),
    'welding': ([320, 480, 960], 960),
    'oil': ([320, 480, 960], 960),
    'paint': ([320, 480, 960], 960),
    'scanner': ([320, 480, 960], 960),
    'shop': ([480, 960], 960),
    'stand': ([480, 960], 960),
    'fluid': ([320, 480, 960], 960),
    'polish': ([480, 960], 960),
}
QUALITY = {320: 62, 360: 62, 480: 62, 960: 64, 1440: 64}
GALLERY = ['hero', 'engine', 'brakes', 'welding', 'oil', 'paint', 'polish', 'scanner', 'shop', 'stand']

def main():
    if MARKER.exists():
        print('images already optimized')
        return
    if (IMG / '.v3').exists():
        for role in GALLERY:
            src = IMG / f'{role}-960.webp'
            if not src.exists():
                print('missing', src)
                continue
            im = Image.open(src).convert('RGB')
            w = 360; h = max(1, round(w * im.height / im.width))
            im.resize((w, h), Image.LANCZOS).save(IMG / f'{role}-360.webp', 'WEBP', quality=62, method=6)
        MARKER.write_text('v4 360 gallery copies\n', encoding='utf-8')
        print('360 gallery images written')
        return
    masters = {}
    for role, (targets, src_w) in JOBS.items():
        src = IMG / f'{role}-{src_w}.webp'
        if not src.exists():
            opts = sorted(IMG.glob(f'{role}-*.webp'), key=lambda p: int(p.stem.rsplit('-', 1)[1]), reverse=True)
            if not opts:
                print('missing master for', role)
                continue
            src = opts[0]
        im = Image.open(src).convert('RGB')
        masters[role] = (im, targets)
    wanted = set()
    for role, (targets, _) in JOBS.items():
        for w in targets:
            wanted.add(f'{role}-{w}.webp')
    for p in list(IMG.glob('*.webp')):
        if p.name not in wanted:
            p.unlink()
            print('deleted', p.name)
        else:
            p.unlink()
    total = 0
    for role, (im, targets) in masters.items():
        for w in targets:
            h = max(1, round(w * im.height / im.width))
            r = im.resize((w, h), Image.LANCZOS)
            p = IMG / f'{role}-{w}.webp'
            r.save(p, 'WEBP', quality=QUALITY.get(w, 64), method=6)
            total += p.stat().st_size
            print(p.name, p.stat().st_size, r.size)
    MARKER.write_text('v4 quality 62/64\n', encoding='utf-8')
    print('total image bytes', total)

if __name__ == '__main__':
    main()
