# -*- coding: utf-8 -*-
"""Rebuild the JJ Auto Solutions stylesheets and script from the Yummm base.

Usage: python3 tools/theme.py <base_css_dir> <out_assets_dir>
The base directory must hold site.css, 3d.css, theme.css, vivid.css and site.js
fetched from the public yummm-donut repository.
"""
import pathlib, re, sys

M = {
 '#FFFFFF':'#FFFFFF','#FFF8EE':'#FFFDF8','#FFFBF4':'#FFFFFF',
 '#FFF9F0':'#F6F5F1','#FBF3E2':'#F6F5F1','#FFF2E4':'#ECEBE5','#F3E5CC':'#E7E5DE',
 '#0B0908':'#0F1216','#151110':'#16191D','#1D1613':'#1B1F24','#1C1613':'#1A1E23','#2A211C':'#23282E',
 '#2A1710':'#16191D','#3A2418':'#1F252C','#5E4030':'#495057','#7A5A47':'#5C646D','#7A5B49':'#5C646D','#5B3B2B':'#4D555E',
 '#9C8471':'#8B939C','#7D6B57':'#6E7780','#D8C6B2':'#C9CFD6','#E3D2BF':'#D3D8DE','#DCC6B0':'#C6CCD3','#E1CCB6':'#C0C6CE',
 '#FFF4E8':'#F1F0EB','#FFF5E8':'#F5F4F0','#FFF6E8':'#F5F4F0','#FFF6E6':'#F4F3EE','#FFF3E6':'#F4F3EE','#FFF3E3':'#F4F3EE',
 '#FFF4E6':'#F4F3EF','#FFEEDC':'#F3F1EC','#FFF9EE':'#F8F7F3','#FFF1E3':'#F3F2ED','#FFF1D8':'#FBF1D2','#F1DFC8':'#E1E4E8',
 '#F3E4D2':'#EAE8E1','#F9EAD8':'#EDEBE4','#F3E3CE':'#E9E7DF','#F1E1CD':'#E4E2DB','#FFF7E4':'#FBF4DE','#FFF7E2':'#FBF4DE',
 '#FFF0E6':'#F8EFE7','#FFF3E4':'#F6F0E8','#F1F7EE':'#EDF4EF',
 '#A61D44':'#C2410C','#7C1230':'#9A3412','#8F1B3D':'#A83A10','#B3214E':'#D2460F','#9B1B48':'#B03C0D',
 '#B02452':'#B23C0E','#8C1D45':'#94330F','#C0305C':'#D24A18','#C9587C':'#D9734A','#FF9DBB':'#F2A65A','#FFB3C8':'#F7B77E',
 '#F58CAE':'#E88850','#FFE9F1':'#F7EDE4','#FBEDF2':'#F4EFEA','#FFF0F4':'#F6F1EB','#FFEEF4':'#F7F1EB','#FFF1F5':'#F8F2EC',
 '#F4A9C0':'#8EC1E8','#F08CA8':'#6FB0DF','#F6D6E0':'#D7E7F4','#F8DCE4':'#DCE9F4','#F8DCE6':'#DCE9F4','#F3D3DD':'#D9E5F0',
 '#F4C2CE':'#BFD6EA','#F26A96':'#4E8FBF','#D94A7A':'#2F6FA3','#FF8FB0':'#7DB4E0','#E0447A':'#3F7FB0',
 '#E4B04F':'#E8A400','#E4A93A':'#EDB000','#E4AE4B':'#E5A200','#F6D28A':'#FFD166','#F8D48C':'#FFD978','#F2C673':'#FFD166',
 '#D9A447':'#C98A00','#C9922F':'#B87D00','#D9B466':'#C9952B','#B98A3A':'#A87B1E','#F6CE86':'#FFD166','#FFE2A6':'#FFE3A3',
 '#EFBC5C':'#F2B933','#FFE9BC':'#FFEFC2','#F6C673':'#FFD166','#96620F':'#8A5A00','#94600C':'#8A5D00','#7A5410':'#7A4E00',
 '#75500F':'#7A4E00','#C0913F':'#B8860B','#E8B45C':'#F0B53C',
 '#6D3FA6':'#3D5A80','#F3ECFB':'#EDF1F6','#5A2F93':'#31465F','#4E2A7C':'#2A3C52','#D2B4FA':'#B9CCE0','#F4F0FC':'#EEF2F7',
 '#F4EEFC':'#EFF2F6','#E6D9F3':'#D5DEE8','#8B5CC7':'#5C7B9E',
 '#D7A05E':'#9AA5B1','#C0844A':'#7C8794','#9C6634':'#65707C','#A97240':'#707B88','#B47B46':'#77828F','#BE844D':'#7D8895',
 '#C98D55':'#838E9B','#D9A05E':'#9AA5B1','#8A4A1E':'#5C646D',
}
RGBA = {
 '255,233,241':'214,229,242','255,241,216':'255,236,204','246,210,138':'255,209,102','244,169,192':'142,193,232',
 '166,29,68':'194,65,12','228,176,79':'232,164,0','70,40,20':'20,24,29','42,23,16':'22,25,29',
 '20,10,7':'12,14,17','14,7,4':'12,14,17','251,243,226':'246,245,241','11,9,8':'11,13,16',
 '255,249,240':'246,245,241','190,140,50':'180,125,0','217,58,112':'210,70,18','241,223,200':'226,228,232',
 '228,180,92':'232,170,30','124,18,48':'154,52,18','44,26,16':'22,25,29',
}
BAD = re.compile(r'Glyph|CupScene|Donut3D|DonutMini|MenuHead__donut|SpinScene|Seal\b')

def split_rules(css):
    out=[]; i=0; n=len(css)
    while i<n:
        j=css.find('{', i)
        if j<0:
            if css[i:].strip(): out.append(('RAW', css[i:], False))
            break
        prelude=css[i:j].strip()
        depth=1; k=j+1
        while k<n and depth:
            if css[k]=='{': depth+=1
            elif css[k]=='}': depth-=1
            k+=1
        out.append((prelude, css[j+1:k-1], prelude.startswith('@')))
        i=k
    return out

def clean(css):
    res=[]
    for pre,body,is_at in split_rules(css):
        if pre=='RAW':
            res.append(body); continue
        if is_at:
            if pre.startswith(('@media','@supports','@layer')):
                body2=clean(body)
                if body2.strip(): res.append(pre+'{'+body2+'}')
            else:
                res.append(pre+'{'+body+'}')
        else:
            parts=[p for p in pre.split(',') if p.strip() and not BAD.search(p)]
            if parts: res.append(', '.join(parts)+'{'+body+'}')
    return ''.join(res)

def transform_css(text):
    for old,new in sorted(M.items(), key=lambda kv:-len(kv[0])):
        text=re.sub(re.escape(old)+r'\b', new, text, flags=re.I)
    for a,b in RGBA.items():
        text=text.replace(a,b)
    text=clean(text)
    text=re.sub(r'/\*.*?\*/','',text,flags=re.S)
    return text

def transform_js(s):
    s=s.replace('const hours = { 0: [6, 18], 1: null, 2: [6, 18], 3: [6, 18], 4: [6, 18], 5: [6, 18], 6: [6, 18] };',
                'const hours = { 0: null, 1: [9, 20], 2: [9, 20], 3: [9, 20], 4: [9, 20], 5: [9, 20.5], 6: [9, 20.5] };')
    s=s.replace('const fmtHour = (hour) => (hour % 12 === 0 ? 12 : hour % 12) + " " + (hour < 12 ? "AM" : "PM");',
                'const fmtHour = (hour) => { const h = Math.floor(hour) % 12 || 12; const m = Math.round((hour - Math.floor(hour)) * 60); return h + (m ? ":" + String(m).padStart(2, "0") : "") + " " + (hour < 12 ? "AM" : "PM"); };')
    s=s.replace('"Showing " + shown + " of " + total + " menu items"','"Showing " + shown + " of " + total + " services"')
    s=s.replace('sectionTotal + (sectionTotal === 1 ? " item" : " items")','sectionTotal + (sectionTotal === 1 ? " service" : " services")')
    s=s.replace('"Showing " + visibleInSection + " of " + sectionTotal + " items"','"Showing " + visibleInSection + " of " + sectionTotal + " services"')
    s=s.replace('// Menu filter, search, section counts, URL hash state and category tiles','// Services filter, search, section counts, URL hash state and category tiles')
    return s

def main():
    src=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    for name in ['site','3d','theme','vivid']:
        css=transform_css((src/f'{name}.css').read_text(encoding='utf-8'))
        (out/f'{name}.css').write_text(css, encoding='utf-8')
        print(name, len(css))
    js=transform_js((src/'site.js').read_text(encoding='utf-8'))
    (out/'site.js').write_text(js, encoding='utf-8')
    print('site.js', len(js))

if __name__=='__main__':
    main()
