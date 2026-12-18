# -*- coding: utf-8 -*-
"""Refresh the stock photos that did not match their alt text."""
import io, json, pathlib, time, urllib.request, urllib.parse
from PIL import Image, ImageStat

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
UA = {"User-Agent": "JJA Solutions static site builder (https://github.com/hammouabdelbasset20-debug/jj-auto-solutions; jjautosolutions2020@gmail.com)",
      "Accept": "image/*,application/json"}

def fetch(url, timeout=35):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def commons_urls(query):
    params = urllib.parse.urlencode({
        "action": "query", "generator": "search",
        "gsrsearch": "filetype:bitmap " + query, "gsrnamespace": "6", "gsrlimit": "15",
        "prop": "imageinfo", "iiprop": "url|mime", "iiurlwidth": "1400", "format": "json",
    })
    try:
        data = json.loads(fetch("https://commons.wikimedia.org/w/api.php?" + params, 30).decode("utf-8", "ignore"))
    except Exception as e:
        print("commons err", e); return []
    pages = (data.get("query") or {}).get("pages") or {}
    out = []
    for page in pages.values():
        info = (page.get("imageinfo") or [{}])[0]
        u = info.get("thumburl") or info.get("url")
        if u and u.lower().split("?")[0].endswith((".jpg", ".jpeg", ".png")):
            out.append(u)
    return out

def crop_ratio(im, ratio, focus=(0.5, 0.5)):
    w, h = im.size; cur = w / h
    if cur > ratio:
        nw = int(h * ratio); x = int((w - nw) * focus[0]); return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = int((h - nh) * focus[1]); return im.crop((0, y, w, y + nh))

def out_widths(name):
    if name in ("hero", "band"): return [480, 960, 1440]
    if name == "under": return [480]
    return [480, 960]

def save(im_cropped, name):
    ratio = im_cropped.width / im_cropped.height
    for wd in out_widths(name):
        h = max(1, round(wd / ratio))
        r = im_cropped.resize((wd, h), Image.LANCZOS)
        p = IMG / f"{name}-{wd}.webp"
        q = 72
        while True:
            r.save(p, "WEBP", quality=q, method=6)
            if p.stat().st_size <= 115 * 1024 or q <= 24: break
            q -= 4
        print("saved", p.name, p.stat().st_size)

ROLES = [
 ("band", 1.0, (0.45, 0.5), ["classic car", "auto repair shop", "garage interior"]),
 ("brakes", 4/3, (0.5, 0.5), ["brake disc", "brake caliper", "car brake"]),
 ("welding", 4/3, (0.45, 0.5), ["welding", "welder", "arc welding"]),
 ("oil", 4/3, (0.5, 0.5), ["oil change", "engine oil", "motor oil"]),
 ("fluid", 4/3, (0.5, 0.5), ["radiator car", "coolant", "antifreeze"]),
 ("under", 4/5, (0.5, 0.5), ["automobile repair lift", "car lift", "auto mechanic"]),
 ("brakepad", 4/3, (0.5, 0.5), ["brake disc", "brake pads", "brake rotor"]),
]
GOOD = {"hero", "engine", "paint", "polish", "scanner", "shop", "stand", "bw"}

def main():
    IMG.mkdir(parents=True, exist_ok=True)
    used = set()
    for name, ratio, focus, queries in ROLES:
        pool = []
        for q in queries:
            found = commons_urls(q)
            print("query", name, q, "->", len(found))
            pool += found
            if len(pool) >= 8: break
            time.sleep(0.4)
        saved = False
        for url in pool:
            if url in used: continue
            try:
                data = fetch(url, 45)
                im = Image.open(io.BytesIO(data)).convert("RGB")
                if im.width < 800 or im.height < 560: continue
                std = ImageStat.Stat(im.convert("L")).stddev[0]
                if std < 16: continue
                used.add(url)
                save(crop_ratio(im, ratio, focus), name)
                saved = True; break
            except Exception as e:
                print("skip", name, url, e)
        if not saved:
            print("FAILED", name, "pool", len(pool))
        time.sleep(0.4)

if __name__ == "__main__":
    main()
