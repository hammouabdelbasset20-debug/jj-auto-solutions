# -*- coding: utf-8 -*-
"""Build logo, icons, social image and download stock photos from Pexels.

Run inside the repository root: python3 tools/make_assets.py
Photos are free Pexels stock illustrations, never the shop's own.
"""
import io, math, pathlib, re, sys, urllib.request, urllib.parse
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
IMG = ASSETS / "img"
UA = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
      "Accept-Language": "en-US,en;q=0.9"}

def gear_points(cx, cy, ro, ri, n=10, phase=0):
    pts=[]; step=360/n
    for i in range(n):
        for off,r in [(0,ri),(.22,ro),(.5,ro),(.72,ri)]:
            a=math.radians(phase+i*step+step*off)
            pts.append((cx+r*math.cos(a), cy+r*math.sin(a)))
    return pts

def gear_path(cx=32, cy=32, ro=30, ri=24.5):
    pts=gear_points(cx,cy,ro,ri)
    return 'M'+' L'.join(f'{x:.2f} {y:.2f}' for x,y in pts)+' Z'

def make_brand():
    ASSETS.mkdir(parents=True, exist_ok=True)
    d=gear_path()
    logo=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="JJ Auto Solutions">
<title>JJ Auto Solutions</title>
<path d="{d}" fill="#E8A400"/>
<circle cx="32" cy="32" r="19" fill="#16191D"/>
<circle cx="32" cy="32" r="19" fill="none" stroke="#C2410C" stroke-width="1.6"/>
<path d="M27 22v11.5a4.6 4.6 0 0 1-9.2 0M45 22v11.5a4.6 4.6 0 0 1-9.2 0" fill="none" stroke="#FFFDF8" stroke-width="4" stroke-linecap="round"/>
<circle cx="32" cy="32" r="2.2" fill="#E8A400"/>
</svg>
'''
    (ASSETS/"logo.svg").write_text(logo, encoding="utf-8")
    mark=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="JJ Auto Solutions mark">
<path d="{d}" fill="#E8A400"/>
<circle cx="32" cy="32" r="17.5" fill="#16191D"/>
<circle cx="32" cy="32" r="7" fill="none" stroke="#C2410C" stroke-width="4.5"/>
<circle cx="32" cy="32" r="2.2" fill="#FFFDF8"/>
</svg>
'''
    (ASSETS/"logo-mark.svg").write_text(mark, encoding="utf-8")

    def draw_logo_img(size, bg=None, ss=4):
        S=size*ss; img=Image.new("RGBA",(S,S),(0,0,0,0)); dr=ImageDraw.Draw(img); sc=S/64.0
        if bg is not None: dr.rectangle([0,0,S,S], fill=bg)
        dr.polygon([(x*sc,y*sc) for x,y in gear_points(32,32,30,24.5)], fill=(232,164,0,255))
        cx=cy=32*sc; r=19*sc
        dr.ellipse([cx-r,cy-r,cx+r,cy+r], fill=(22,25,29,255), outline=(194,65,12,255), width=max(1,int(1.6*sc)))
        w=max(2,int(4*sc)); rr=4.6*sc
        for x in (27,45):
            dr.line([(x*sc,22*sc),(x*sc,33.5*sc)], fill=(255,253,248,255), width=w)
            bx=x*sc; by=33.5*sc
            dr.arc([bx-2*rr,by-rr,bx,by+rr], start=0, end=180, fill=(255,253,248,255), width=w)
        rr2=2.2*sc; dr.ellipse([cx-rr2,cy-rr2,cx+rr2,cy+rr2], fill=(232,164,0,255))
        return img.resize((size,size), Image.LANCZOS)

    for s,name in [(16,"favicon-16.png"),(32,"favicon-32.png"),(48,"favicon-48.png")]:
        draw_logo_img(s).save(ASSETS/name)
    draw_logo_img(180, bg=(246,245,241,255)).save(ASSETS/"apple-touch-icon.png")

    # Open Graph card 1200x630
    W,H=1200,630
    img=Image.new("RGB",(W,H),(15,18,22))
    layer=Image.new("RGBA",(W,H),(0,0,0,0)); dr=ImageDraw.Draw(layer)
    dr.ellipse([760,-160,1420,420], fill=(232,164,0,70))
    dr.ellipse([-180,330,380,760], fill=(35,95,168,70))
    layer=layer.filter(ImageFilter.GaussianBlur(120))
    img=Image.alpha_composite(img.convert("RGBA"), layer); dr=ImageDraw.Draw(img)
    dr.rectangle([56,72,64,558], fill=(194,65,12,255))
    def font(names, size):
        for path in names:
            try: return ImageFont.truetype(path, size)
            except OSError: pass
        return ImageFont.load_default()
    F1=font(["/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],112)
    F2=font(["/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],52)
    F3=font(["/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Regular.otf","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"],31)
    F4=font(["/usr/share/fonts/opentype/urw-base35/NimbusSansNarrow-Bold.otf","/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],30)
    dr.text((100,96),"JJ AUTO", font=F1, fill=(246,245,241,255))
    dr.text((100,196),"SOLUTIONS", font=F1, fill=(255,209,102,255))
    dr.text((102,330),"Auto repair in Fort Mill, SC", font=F2, fill=(246,245,241,255))
    dr.text((102,406),"2950 Old Nation Rd · Fort Mill, SC 29715", font=F3, fill=(201,207,214,255))
    dr.text((102,452),"Call (910) 299-2873", font=F3, fill=(201,207,214,255))
    dr.rounded_rectangle([100,508,560,568], radius=30, fill=(232,164,0,255))
    dr.text((126,516),"4.9 from 44 Google reviews", font=F4, fill=(15,18,22,255))
    img.alpha_composite(draw_logo_img(330), (790,150))
    img.convert("RGB").save(ROOT/"og.jpg", quality=86)
    print("brand files written")

# ---------------- stock photos ----------------

def fetch(url, timeout=40):
    req=urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def candidates_bing(query, limit=12):
    q=urllib.parse.quote(query)
    out=[]
    for first in (1, 36):
        try:
            html=fetch(f"https://www.bing.com/images/search?q={q}&first={first}&tsc=ImageHoverTitle", timeout=30).decode("utf-8","ignore")
        except Exception as e:
            print("bing fail", e); continue
        for m in re.finditer(r'murl(?:&quot;|\\"|")\s*:\s*(?:&quot;|\\"|")(https://images\.pexels\.com/photos/[^"&\\]+)', html):
            u=m.group(1).replace("\\/","/")
            if u not in out: out.append(u)
            if len(out)>=limit: return out
    return out

def candidates_pexels(query, limit=12):
    q=urllib.parse.quote(query)
    out=[]
    try:
        html=fetch(f"https://www.pexels.com/search/{q}/", timeout=40).decode("utf-8","ignore")
    except Exception as e:
        print("pexels fail", e); return out
    for m in re.finditer(r'https://images\.pexels\.com/photos/\d+/[^"\'\s?<>]+\.(?:jpe?g|png)', html):
        u=m.group(0).replace("&amp;","&")
        if u not in out: out.append(u)
        if len(out)>=limit: break
    return out

def crop_ratio(im, ratio, focus=(0.5,0.5)):
    w,h=im.size; cur=w/h
    if cur>ratio:
        nw=int(h*ratio); x=int((w-nw)*focus[0]); return im.crop((x,0,x+nw,h))
    nh=int(w/ratio); y=int((h-nh)*focus[1]); return im.crop((0,y,w,y+nh))

def save_webp(im_cropped, name, widths, q=72):
    done=[]
    for wd in widths:
        h=max(1, round(wd/im_cropped.width*im_cropped.height))
        r=im_cropped.resize((wd,h), Image.LANCZOS)
        p=IMG/f"{name}-{wd}.webp"
        qual=q
        while True:
            r.save(p, "WEBP", quality=qual, method=6)
            if p.stat().st_size<=115*1024 or qual<=30: break
            qual-=4
        done.append((p.name, p.stat().st_size, qual))
    return done

ROLES = [
 ("hero", 1.0, [480,960,1440], (0.42,0.5), ["site:pexels.com auto repair garage car lift", "site:pexels.com mechanic garage car lift"]),
 ("band", 1.0, [480,960,1440], (0.45,0.5), ["site:pexels.com red classic car hood open workshop", "site:pexels.com classic car engine mechanic"]),
 ("engine", 4/3, [480,960], (0.5,0.5), ["site:pexels.com mechanic hands engine bay car repair", "site:pexels.com car engine repair"]),
 ("brakes", 4/3, [480,960], (0.5,0.5), ["site:pexels.com brake disc caliper car wheel", "site:pexels.com brake repair mechanic"]),
 ("welding", 4/3, [480,960], (0.45,0.5), ["site:pexels.com welder sparks welding workshop", "site:pexels.com welding metal sparks"]),
 ("oil", 4/3, [480,960], (0.5,0.5), ["site:pexels.com pouring oil car engine", "site:pexels.com oil change mechanic"]),
 ("paint", 4/5, [480,960], (0.5,0.45), ["site:pexels.com car spray paint booth worker", "site:pexels.com car painting body shop"]),
 ("polish", 4/3, [480,960], (0.55,0.45), ["site:pexels.com polishing car body panel", "site:pexels.com car detailing polish"]),
 ("scanner", 4/3, [480,960], (0.55,0.5), ["site:pexels.com car diagnostic scanner obd tool", "site:pexels.com mechanic diagnostic scanner engine"]),
 ("shop", 4/3, [480,960], (0.55,0.5), ["site:pexels.com auto repair shop bay night", "site:pexels.com mechanic garage interior"]),
 ("stand", 4/3, [480,960], (0.55,0.5), ["site:pexels.com engine stand mechanic garage", "site:pexels.com mechanic working engine workshop"]),
 ("fluid", 4/3, [480,960], (0.5,0.5), ["site:pexels.com pouring antifreeze coolant car radiator", "site:pexels.com refilling car fluid hood"]),
 ("under", 4/5, [480], (0.5,0.5), ["site:pexels.com mechanic working under car lift", "site:pexels.com undercarriage car repair"]),
 ("brakepad", 4/3, [480,960], (0.5,0.5), ["site:pexels.com brake rotor close up car", "site:pexels.com brake disc hub"]),
 ("bw", 4/3, [480,960], (0.45,0.45), ["site:pexels.com mechanic checking car engine black and white", "site:pexels.com mechanic engine hood open"]),
]

def make_photos():
    IMG.mkdir(parents=True, exist_ok=True)
    used=set()
    for name, ratio, widths, focus, queries in ROLES:
        if all((IMG/f"{name}-{w}.webp").exists() for w in widths):
            print("exists", name); continue
        pool=[]
        for q in queries:
            pool += candidates_bing(q)
            if len(pool)>=6: break
        if not pool:
            for q in queries:
                pool += candidates_pexels(q.replace("site:pexels.com ",""))
                if len(pool)>=6: break
        ok=False
        for url in pool:
            if url in used: continue
            try:
                data=fetch(url, timeout=45)
                im=Image.open(io.BytesIO(data)).convert("RGB")
                if im.width<700 or im.height<500: continue
                used.add(url)
                cropped=crop_ratio(im, ratio, focus)
                info=save_webp(cropped, name, widths)
                print("saved", name, url, im.size, info); ok=True; break
            except Exception as e:
                print("skip", name, url, e)
        if not ok:
            print("FAILED photo", name, "candidates", len(pool))

def main():
    make_brand()
    make_photos()

if __name__=="__main__":
    main()
