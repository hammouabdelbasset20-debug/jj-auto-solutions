# -*- coding: utf-8 -*-
"""Fetch the remaining Pexels stock photos for the JJ Auto Solutions site."""
import io, pathlib, re, time, urllib.request, urllib.parse
from PIL import Image, ImageStat

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}

def fetch(url, timeout=35):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def bing_urls(query):
    q = urllib.parse.quote(query)
    urls = []
    for endpoint in (
        f"https://www.bing.com/images/async?q={q}&first=0&count=35&mkt=en-US&adlt=off",
        f"https://www.bing.com/images/search?q={q}&form=HDRSC2&first=1",
    ):
        try:
            html = fetch(endpoint, 25).decode("utf-8", "ignore")
        except Exception as e:
            print("bing err", e); time.sleep(1); continue
        for m in re.finditer(r'murl(?:&quot;|\\"|")\s*:\s*(?:&quot;|\\"|")(https?:[^"&]+)', html):
            u = m.group(1).replace("\\/", "/").replace("&amp;", "&")
            if any(d in u for d in ("images.pexels.com", "images.unsplash.com", "plus.unsplash.com")) and u not in urls:
                urls.append(u)
        if urls: break
    return urls

def crop_ratio(im, ratio, focus=(0.5, 0.5)):
    w, h = im.size; cur = w / h
    if cur > ratio:
        nw = int(h * ratio); x = int((w - nw) * focus[0]); return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = int((h - nh) * focus[1]); return im.crop((0, y, w, y + nh))

def out_widths(name):
    if name in ("hero", "band"): return [480, 960, 1440]
    if name == "under": return [480]
    return [480, 960]

def valid_existing(name):
    for wd in out_widths(name):
        p = IMG / f"{name}-{wd}.webp"
        if not p.exists() or p.stat().st_size < 4000: return False
    return True

def save(im_cropped, name):
    ratio = im_cropped.width / im_cropped.height
    done = []
    for wd in out_widths(name):
        h = max(1, round(wd / ratio))
        r = im_cropped.resize((wd, h), Image.LANCZOS)
        p = IMG / f"{name}-{wd}.webp"
        q = 72
        while True:
            r.save(p, "WEBP", quality=q, method=6)
            if p.stat().st_size <= 115 * 1024 or q <= 24: break
            q -= 4
        done.append((p.name, p.stat().st_size, q))
    return done

ROLES = [
 ("hero", 1.0, (0.42, 0.5), ["auto repair garage", "car repair shop", "mechanic garage"]),
 ("band", 1.0, (0.45, 0.5), ["classic car garage", "red classic car", "classic car mechanic"]),
 ("engine", 4/3, (0.5, 0.5), ["car engine repair", "mechanic engine", "car engine"]),
 ("brakes", 4/3, (0.5, 0.5), ["brake repair", "brake disc", "car brakes"]),
 ("welding", 4/3, (0.45, 0.5), ["welding sparks", "welder", "welding workshop"]),
 ("oil", 4/3, (0.5, 0.5), ["car oil", "oil change", "motor oil"]),
 ("paint", 4/5, (0.5, 0.45), ["car painting", "spray paint car", "car paint booth"]),
 ("polish", 4/3, (0.55, 0.45), ["car polishing", "car detailing", "buffing car"]),
 ("scanner", 4/3, (0.55, 0.5), ["car diagnostic", "car scanner", "obd scanner"]),
 ("shop", 4/3, (0.55, 0.5), ["auto repair shop", "mechanic garage", "car workshop"]),
 ("stand", 4/3, (0.55, 0.5), ["car engine repair", "mechanic engine", "engine repair"]),
 ("fluid", 4/3, (0.5, 0.5), ["car coolant", "antifreeze car", "radiator car"]),
 ("under", 4/5, (0.5, 0.5), ["mechanic car lift", "mechanic under car", "car service lift"]),
 ("brakepad", 4/3, (0.5, 0.5), ["brake rotor", "brake disc", "brake pads"]),
 ("bw", 4/3, (0.45, 0.45), ["car mechanic", "mechanic engine", "engine repair"]),
]
FALLBACK = ["car repair", "auto mechanic", "car service", "mechanic"]

def main():
    IMG.mkdir(parents=True, exist_ok=True)
    used = set()
    for name, ratio, focus, queries in ROLES:
        for wd in out_widths(name):
            p = IMG / f"{name}-{wd}.webp"
            if p.exists() and p.stat().st_size < 4000:
                p.unlink()
        if valid_existing(name):
            print("ok", name); continue
        pool = []
        for q in queries:
            found = bing_urls(q)
            print("query", name, q, "->", len(found))
            pool += found
            if len(pool) >= 6: break
            time.sleep(1)
        if len(pool) < 3:
            for q in FALLBACK:
                found = bing_urls(q)
                print("fallback", name, q, "->", len(found))
                pool += found
                if len(pool) >= 8: break
                time.sleep(1)
        saved = False
        for url in pool:
            if url in used: continue
            try:
                data = fetch(url, 45)
                im = Image.open(io.BytesIO(data)).convert("RGB")
                if im.width < 800 or im.height < 560: continue
                std = ImageStat.Stat(im.convert("L")).stddev[0]
                if std < 12: continue
                used.add(url)
                info = save(crop_ratio(im, ratio, focus), name)
                print("saved", name, url, im.size, info)
                saved = True; break
            except Exception as e:
                print("skip", name, url, e)
        if not saved:
            print("FAILED", name, "pool", len(pool))
        time.sleep(1)

if __name__ == "__main__":
    main()
