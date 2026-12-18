# -*- coding: utf-8 -*-
"""Fetch clean free-licence stock photos for the JJ Auto Solutions site."""
import io, json, pathlib, re, time, urllib.request, urllib.parse
from PIL import Image, ImageStat

ROOT = pathlib.Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
UA = {"User-Agent": "JJAytoSolutionsSiteBot/1.0 (static business site; contact jjautosolutions2020@gmail.com)"}

def fetch(url, timeout=35):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def commons_urls(query):
    params = urllib.parse.urlencode({
        "action": "query", "generator": "search",
        "gsrsearch": "filetype:bitmap " + query, "gsrnamespace": "6", "gsrlimit": "12",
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
 ("band", 1.0, (0.45, 0.5), ["classic car workshop", "auto repair shop interior", "vintage car garage"]),
 ("engine", 4/3, (0.5, 0.5), ["car engine repair", "mechanic engine", "car engine"]),
 ("brakes", 4/3, (0.5, 0.5), ["brake disc caliper", "brake repair", "car brakes"]),
 ("welding", 4/3, (0.45, 0.5), ["welding sparks", "arc welding workshop", "welder metal"]),
 ("oil", 4/3, (0.5, 0.5), ["oil change car", "motor oil engine", "engine oil"]),
 ("paint", 4/5, (0.5, 0.45), ["car painting spray", "auto body paint", "car paint booth"]),
 ("polish", 4/3, (0.55, 0.45), ["car polishing", "car detailing", "buffing car"]),
 ("scanner", 4/3, (0.55, 0.5), ["car diagnostic", "obd scanner car", "diagnostic tool car"]),
 ("shop", 4/3, (0.55, 0.5), ["auto repair shop interior", "mechanic garage", "car workshop"]),
 ("stand", 4/3, (0.55, 0.5), ["car engine repair", "mechanic engine", "engine repair"]),
 ("fluid", 4/3, (0.5, 0.5), ["car coolant radiator", "antifreeze car", "radiator car"]),
 ("under", 4/5, (0.5, 0.5), ["car on lift mechanic", "auto repair lift", "mechanic under car"]),
 ("brakepad", 4/3, (0.5, 0.5), ["brake rotor", "brake disc", "brake pads"]),
 ("bw", 4/3, (0.45, 0.45), ["car mechanic", "mechanic engine", "engine repair"]),
]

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
            found = commons_urls(q)
            print("query", name, q, "->", len(found))
            pool += found
            if len(pool) >= 6: break
            time.sleep(0.3)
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
        time.sleep(0.3)

if __name__ == "__main__":
    main()
