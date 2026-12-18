# -*- coding: utf-8 -*-
"""Build the single minified stylesheet and script from tools/css_source.css
and assets/site.js, with short class and custom-property names applied
consistently to the six generated HTML pages, the CSS and the JS.
"""
import re, pathlib, string, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
ASSETS = ROOT / "assets"
PAGES = ["index.html", "services.html", "repairs.html", "gallery.html", "about.html", "contact.html"]

ALPHA = string.ascii_letters
REST = string.ascii_letters + string.digits

def short_names(n):
    names = list(ALPHA)
    for a in ALPHA:
        for b in REST:
            names.append(a + b)
    for a in ALPHA:
        for b in REST:
            for c in REST:
                names.append(a + b + c)
    return names[:n]

def split_top(css, start):
    out = []; i = 0; n = len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0:
            break
        pre = css[i:j].strip()
        depth = 1; k = j + 1
        while k < n and depth:
            if css[k] == '{': depth += 1
            elif css[k] == '}': depth -= 1
            k += 1
        out.append((pre, css[j + 1:k - 1]))
        i = k
    return out

def is_at(pre):
    return pre.strip().startswith('@')

def collect_preludes(css):
    sels = []
    for pre, body in split_top(css, 0):
        if pre.startswith(('@media', '@supports', '@layer', '@starting-style', '@container', '@scope')):
            sels += collect_preludes(body)
        elif is_at(pre):
            continue
        else:
            sels.append(pre)
    return sels

def rename_classes_prelude(pre, cmap):
    return re.sub(r'\.([A-Za-z_][A-Za-z0-9_-]*)', lambda m: '.' + cmap.get(m.group(1), m.group(1)), pre)

def rename_vars(text, vmap):
    return re.sub(r'(?<![\w-])--[A-Za-z0-9_-]+', lambda m: vmap.get(m.group(0), m.group(0)), text)

def transform_css(css, cmap, vmap):
    out = []
    for pre, body in split_top(css, 0):
        if pre.startswith(('@media', '@supports', '@layer', '@starting-style', '@container', '@scope')):
            out.append(rename_vars(pre, vmap) + '{' + transform_css(body, cmap, vmap) + '}')
        elif is_at(pre):
            out.append(rename_vars(pre, vmap) + '{' + rename_vars(body, vmap) + '}')
        else:
            out.append(rename_classes_prelude(rename_vars(pre, vmap), cmap) + '{' + rename_vars(body, vmap) + '}')
    return ''.join(out)

def minify_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    css = re.sub(r'\s+', ' ', css).strip()
    css = re.sub(r'\s*([{};,])\s*', r'\1', css)
    css = re.sub(r':\s+', ':', css)
    css = re.sub(r';}', '}', css)
    css = re.sub(r'\(\s+', '(', css)
    css = re.sub(r'\s+\)', ')', css)
    return css

def minify_js(src):
    src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    MULTI = ('>>>=', '===', '!==', '>>>', '**=', '<<=', '>>=', '&&=', '||=', '??=', '=>', '==', '!=', '<=', '>=', '&&', '||', '??', '?.', '++', '--', '+=', '-=', '*=', '/=', '%=', '&=', '|=', '^=', '<<', '>>', '**')
    out = []
    i = 0; n = len(src)
    prev_word = False
    def emit(tok, word=False):
        nonlocal prev_word
        if out and tok:
            p = out[-1]
            need = False
            pa = (p[-1].isalnum() or p[-1] in '_$')
            ta = (tok[0].isalnum() or tok[0] in '_$')
            if pa and ta: need = True
            elif p == '+' and tok == '+': need = True
            elif p == '-' and tok == '-': need = True
            elif p == '/' and tok[0] in '/*': need = True
            elif prev_word and tok[0] in '/"\'`': need = True
            if need: out.append(' ')
        out.append(tok)
        prev_word = word
    while i < n:
        ch = src[i]
        if ch in ' \t\r\n':
            i += 1; continue
        if src.startswith('//', i):
            j = src.find('\n', i)
            i = n if j < 0 else j + 1
            continue
        if ch in '"\'`':
            q = ch; j = i + 1
            while j < n:
                if src[j] == '\\': j += 2; continue
                if src[j] == q: j += 1; break
                j += 1
            emit(src[i:j]); i = j; continue
        if ch == '/' and _is_regex_start(out):
            j = i + 1; in_class = False
            while j < n:
                c = src[j]
                if c == '\\': j += 2; continue
                if c == '[': in_class = True
                elif c == ']': in_class = False
                elif c == '/' and not in_class:
                    j += 1
                    while j < n and src[j].isalpha(): j += 1
                    break
                j += 1
            emit(src[i:j]); i = j; continue
        matched_op = None
        for op in MULTI:
            if src.startswith(op, i):
                matched_op = op; break
        if matched_op:
            emit(matched_op); i += len(matched_op); continue
        if ch.isdigit() or (ch == '.' and i + 1 < n and src[i + 1].isdigit()):
            j = i
            while j < n and (src[j].isdigit() or src[j] in 'xXabcdefABCDEF.'):
                j += 1
            emit(src[i:j]); i = j; continue
        if ch.isalnum() or ch in '_$':
            j = i
            while j < n and (src[j].isalnum() or src[j] in '_$'):
                j += 1
            emit(src[i:j], True); i = j; continue
        emit(ch); i += 1
    return ''.join(out)

def _is_regex_start(out):
    if not out: return True
    s = ''.join(out[-8:])
    m = re.search(r'([A-Za-z_$][A-Za-z0-9_$]*|[\)\]\}A-Za-z0-9_$"\'])\s*$', s)
    if not m: return True
    tok = m.group(1)
    if tok in ('return', 'typeof', 'case', 'do', 'else', 'in', 'of', 'new', 'delete', 'void', 'throw', 'instanceof', 'yield', 'await'): return True
    if tok[-1] in ')]}"\'' or tok[-1].isalnum() or tok[-1] in '_$': return False
    return True

PROP_MAP = {
    'inline-size':'width','block-size':'height',
    'min-inline-size':'min-width','max-inline-size':'max-width',
    'min-block-size':'min-height','max-block-size':'max-height',
    'inset-inline-start':'left','inset-inline-end':'right',
    'inset-block-start':'top','inset-block-end':'bottom',
    'margin-inline-start':'margin-left','margin-inline-end':'margin-right',
    'margin-block-start':'margin-top','margin-block-end':'margin-bottom',
    'padding-inline-start':'padding-left','padding-inline-end':'padding-right',
    'padding-block-start':'padding-top','padding-block-end':'padding-bottom',
    'border-inline-start':'border-left','border-inline-end':'border-right',
    'border-block-start':'border-top','border-block-end':'border-bottom',
    'border-inline-start-color':'border-left-color','border-inline-end-color':'border-right-color',
    'border-block-start-color':'border-top-color','border-block-end-color':'border-bottom-color',
    'border-inline-start-width':'border-left-width','border-inline-end-width':'border-right-width',
    'border-block-start-width':'border-top-width','border-block-end-width':'border-bottom-width',
    'border-inline-start-style':'border-left-style','border-inline-end-style':'border-right-style',
    'border-block-start-style':'border-top-style','border-block-end-style':'border-bottom-style',
    'scroll-padding-block-start':'scroll-padding-top','scroll-padding-block-end':'scroll-padding-bottom',
    'scroll-padding-inline-start':'scroll-padding-left','scroll-padding-inline-end':'scroll-padding-right',
    'scroll-margin-block-start':'scroll-margin-top','scroll-margin-block-end':'scroll-margin-bottom',
    'scroll-margin-inline-start':'scroll-margin-left','scroll-margin-inline-end':'scroll-margin-right',
}

def _hex_rgba(m):
    r, g, b, a = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
    if a is None:
        return '#%02x%02x%02x' % (r, g, b)
    ai = max(0, min(255, round(float(a) * 255)))
    return '#%02x%02x%02x%02x' % (r, g, b, ai)

def _short_hex(m):
    h = m.group(1)
    if len(h) == 8 and h[0] == h[1] and h[2] == h[3] and h[4] == h[5] and h[6] == h[7]:
        return '#' + h[0] + h[2] + h[4] + h[6]
    if len(h) == 6 and h[0] == h[1] and h[2] == h[3] and h[4] == h[5]:
        return '#' + h[0] + h[2] + h[4]
    return '#' + h

def _merge_adjacent(css):
    items = split_top(css, 0)
    out = []; i = 0
    while i < len(items):
        pre, body = items[i]
        if pre.startswith(('@media', '@supports', '@layer', '@starting-style', '@container', '@scope')):
            out.append((pre, _merge_adjacent(body))); i += 1; continue
        if pre.startswith('@'):
            out.append((pre, body)); i += 1; continue
        j = i + 1; sels = [pre]
        while j < len(items) and not items[j][0].startswith('@') and items[j][1] == body:
            sels.append(items[j][0]); j += 1
        out.append((','.join(sels), body)); i = j
    return ''.join(p + '{' + b + '}' for p, b in out)

def post_css(css, other_text):
    def prop_repl(m):
        p = m.group(2)
        return m.group(1) + PROP_MAP.get(p, p) + ':'
    css = re.sub(r'([{;])([a-z-]+):', prop_repl, css)
    css = re.sub(r'rgba?\((\d+),(\d+),(\d+)(?:,([0-9.]+))?\)', _hex_rgba, css)
    css = re.sub(r'#([0-9a-fA-F]{6,8})\b', _short_hex, css)
    css = re.sub(r'(?<![\w-])transparent(?![\w-])', '#0000', css)

    def prune_hover_media(c):
        out = []
        for pre, body in split_top(c, 0):
            if pre.startswith('@media (hover:hover)'):
                inner = []
                for p2, b2 in split_top(body, 0):
                    if ':hover' in p2:
                        continue
                    inner.append((p2, b2))
                if inner:
                    out.append((pre, ''.join(p + '{' + b + '}' for p, b in inner)))
            elif pre.startswith(('@media', '@supports', '@starting-style', '@container', '@scope')):
                out.append((pre, prune_hover_media(body)))
            else:
                out.append((pre, body))
        return ''.join(p + '{' + b + '}' for p, b in out)
    css = prune_hover_media(css)
    wm = re.search(r'(--[A-Za-z0-9_-]+):url\("data:image/svg\+xml,%3Csvg%20xmlns%3D%22[^"]*240%2014[^"]*"\)', css)
    if wm:
        wv = wm.group(1)
        css = re.sub(r'-webkit-mask:var\(' + re.escape(wv) + r'\) center/100% 100% no-repeat;mask:var\(' + re.escape(wv) + r'\) center/100% 100% no-repeat',
                     'background:repeating-linear-gradient(90deg,#A87B1E 0 10px,#0000 10px 18px)', css)
    defs = collections.OrderedDict()
    for m in re.finditer(r'(?<![-\w])(--[A-Za-z0-9_-]+):([^;{}]+)', css):
        v, val = m.group(1), m.group(2)
        defs.setdefault(v, []).append(val)
    uses = collections.Counter(re.findall(r'var\((--[A-Za-z0-9_-]+)', css))
    for v, vals in list(defs.items()):
        if len(vals) != 1:
            continue
        val = vals[0]
        in_other = re.search(re.escape(v) + r'(?![A-Za-z0-9_-])', other_text) is not None
        if v not in uses and not in_other:
            css = re.sub(r'(?<![-\w])' + re.escape(v) + r':[^;{}]*;?', '', css)
            continue
        if in_other or 'var(' in val:
            continue
        ref = 'var(' + v + ')'
        u = uses.get(v, 0)
        if (u == 1) or (len(val) < len(ref)):
            css = css.replace(ref, val)
            css = re.sub(r'(?<![-\w])' + re.escape(v) + r':[^;{}]*;?', '', css)
    css = re.sub(r';{2,}', ';', css)
    css = css.replace('{;', '{').replace(';}', '}')
    css = re.sub(r'url\("data:image/svg\+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww\.w3\.org%2F2000%2Fsvg%27%20width%3D%27140%27[^"]*"\)',
        'radial-gradient(circle at 14px 20px,#E4B04F 0 1.5px,#0000 2px),radial-gradient(circle at 84px 30px,#F4A9C0 0 1.3px,#0000 1.8px),radial-gradient(circle at 46px 86px,#8EC1E8 0 1.5px,#0000 2px),radial-gradient(circle at 108px 112px,#FFD166 0 1.4px,#0000 1.9px)',
        css)
    def clean_block(m):
        body = m.group(1)
        if '-webkit-' not in body:
            return m.group(0)
        parts = [p for p in body.split(';') if p]
        plain = set(p.split(':', 1)[0] for p in parts if not p.startswith('-webkit-'))
        keep = []
        for p in parts:
            if p.startswith('-webkit-'):
                prop = p.split(':', 1)[0]
                base = prop[len('-webkit-'):]
                if base in plain and base != 'mask':
                    continue
            keep.append(p)
        return '{' + ';'.join(keep) + '}'
    css = re.sub(r'\{([^{}]*)\}', clean_block, css)
    css = _merge_adjacent(css)
    def hover_trim(m):
        pre, body = m.group(1), m.group(2)
        if ':hover' not in pre:
            return m.group(0)
        drop = ('transform', 'translate', 'scale', 'box-shadow', 'background-image', 'filter', 'text-decoration', 'text-decoration-thickness', 'text-underline-offset')
        parts = [p for p in body.split(';') if p]
        keep = [p for p in parts if p.split(':', 1)[0] not in drop]
        if not keep:
            return ''
        return pre + '{' + ';'.join(keep) + '}'
    css = re.sub(r'([^{}]+)\{([^{}]*)\}', hover_trim, css)
    def rem_px(m):
        n = float(m.group(1)); px = n * 16
        if abs(px - round(px)) < 1e-6:
            r = str(int(round(px))) + 'px'
            if len(r) < len(m.group(0)): return r
        return m.group(0)
    css = re.sub(r'(?<![0-9.])([0-9]*\.?[0-9]+)rem', rem_px, css)
    vals = collections.Counter()
    for m in re.finditer(r':([^;{}]+)(?=[;}])', css):
        v = m.group(1)
        if len(v) > 25:
            vals[v] += 1
    used_names = set(re.findall(r'--[A-Za-z0-9_-]+', css))
    vi = 0; vdefs = []
    for v, n in vals.items():
        if n < 2:
            continue
        save = n * len(v) - (n * 10 + len(v) + 8)
        if save <= 0:
            continue
        while True:
            name = '--z' + str(vi); vi += 1
            if name not in used_names:
                break
        used_names.add(name)
        css = css.replace(':' + v, ':var(' + name + ')')
        vdefs.append(name + ':' + v)
    if vdefs:
        css = re.sub(r'(:root\{)', r'\1' + ';'.join(vdefs) + ';', css, count=1)
    css = re.sub(r'@(media|supports) \(', r'@\1(', css)
    css = _merge_adjacent(css)
    rm = []
    def collect_rm(c):
        out = []; i = 0
        items = split_top(c, 0)
        for pre, body in items:
            if pre.startswith('@media (prefers-reduced-motion:reduce)'):
                rm.append(body)
            else:
                out.append((pre, body))
        return ''.join(p + '{' + b + '}' for p, b in out)
    css = collect_rm(css)
    if rm:
        css += '@media (prefers-reduced-motion:reduce){' + ''.join(rm) + '}'
    css = _merge_adjacent(css)
    return css

def prepare_html(h):
    old_links = ('<link rel="stylesheet" href="assets/site.css?v=1"><link rel="stylesheet" href="assets/3d.css?v=1">'
                 '<link rel="stylesheet" href="assets/theme.css?v=1"><link rel="stylesheet" href="assets/vivid.css?v=1">'
                 '<link rel="stylesheet" href="assets/auto.css?v=1"><script src="assets/site.js?v=1" defer></script>')
    h = h.replace(old_links, '<link rel="stylesheet" href="assets/app.min.css?v=2"><script src="assets/site.js?v=2" defer></script>')
    h = h.replace('assets/site.js?v=1', 'assets/site.js?v=2')
    h = h.replace('sizes="(min-width:64rem) 30rem, 64vw"', 'sizes="(min-width:64rem) 30rem, min(64vw, 14.5rem)"')
    h = h.replace('imagesizes="(min-width:64rem) 30rem, 64vw"', 'imagesizes="(min-width:64rem) 30rem, min(64vw, 14.5rem)"')
    h = h.replace('sizes="(min-width:64rem) 24rem, 68vw"', 'sizes="(min-width:64rem) 24rem, min(68vw, 15rem)"')
    h = h.replace('sizes="(min-width:64rem) 38vw, (min-width:40rem) 48vw, 96vw"',
                  'sizes="(min-width:64rem) 38vw, (min-width:48rem) 48vw, 15rem"')
    h = re.sub(r'(<img class="MenuHead__thumb" src="assets/img/([a-z]+)-480\.webp") srcset="assets/img/\2-480\.webp 480w, assets/img/\2-960\.webp 960w"',
               r'\1 srcset="assets/img/\2-320.webp 320w, assets/img/\2-480.webp 480w, assets/img/\2-960.webp 960w"', h)
    if 'GalleryItem' in h:
        def keep_item(m):
            t = m.group(0)
            if re.search(r'assets/img/(fluid|under|brakepad|bw)-', t):
                return ''
            return t
        h = re.sub(r'<a class="GalleryItem"[^>]*>.*?</a>', keep_item, h, flags=re.S)
        h = h.replace('Fourteen stock photos', 'Ten stock photos')
        h = re.sub(r',"https://[^"]*assets/img/(?:fluid|under|brakepad|bw)-960\.webp"', '', h)
    return h

def main():
    css_src = (TOOLS / 'css_source.css').read_text(encoding='utf-8')
    if (TOOLS / 'site_source.js').exists():
        js_src = (TOOLS / 'site_source.js').read_text(encoding='utf-8')
    else:
        js_src = (ASSETS / 'site.js').read_text(encoding='utf-8')
        a = js_src.find('  // Pointer tilt on category tiles')
        b = js_src.find('  // Vivid motion layer')
        if a >= 0 and b > a:
            js_src = js_src[:a] + js_src[b:]
    htmls = {f: prepare_html(ROOT.joinpath(f).read_text(encoding='utf-8')) for f in PAGES}
    preludes = collect_preludes(css_src)
    cls_count = collections.Counter()
    for pre in preludes:
        for c in re.findall(r'\.([A-Za-z_][A-Za-z0-9_-]*)', pre):
            cls_count[c] += 1
    alltext = css_src + js_src + ''.join(htmls.values())
    var_count = collections.Counter(re.findall(r'--[A-Za-z0-9_-]+', alltext))
    names = short_names(len(cls_count) + len(var_count) + 10)
    cls_order = sorted(cls_count, key=lambda c: -(cls_count[c] * len(c)))
    cmap = {}; idx = 0
    for c in cls_order:
        cmap[c] = names[idx]; idx += 1
    var_order = sorted(var_count, key=lambda v: -(var_count[v] * len(v)))
    vmap = {}
    for v in var_order:
        vmap[v] = '--' + names[idx]; idx += 1
    existing = set()
    for h in htmls.values():
        for attr in re.findall(r'class="([^"]*)"', h):
            existing.update(attr.split())
    collisions = set(cmap.values()) & (existing - set(cmap.keys()))
    if collisions:
        raise SystemExit('class short-name collision: ' + repr(collisions))
    def fix_html(h):
        def repl(m):
            toks = m.group(1).split()
            return 'class="' + ' '.join(cmap.get(t, t) for t in toks) + '"'
        h = re.sub(r'class="([^"]*)"', repl, h)
        h = rename_vars(h, vmap)
        return h
    fixed_html = {}
    for f, h in htmls.items():
        fh = fix_html(h)
        fixed_html[f] = fh
        (ROOT / f).write_text(fh, encoding='utf-8')
    js = js_src
    for old in sorted(cmap, key=len, reverse=True):
        new = cmap[old]
        js = re.sub(r'\.' + re.escape(old) + r'\b', '.' + new, js)
        js = js.replace('"' + old + '"', '"' + new + '"')
        js = js.replace("'" + old + "'", "'" + new + "'")
    js = rename_vars(js, vmap)
    js_min = minify_js(js)
    (ASSETS / 'site.js').write_text(js_min, encoding='utf-8')
    css = transform_css(css_src, cmap, vmap)
    css = minify_css(css)
    other_text = ''.join(fixed_html.values()) + js_min
    css = post_css(css, other_text)
    (ASSETS / 'app.min.css').write_text(css, encoding='utf-8')
    for old in ('site.css', '3d.css', 'theme.css', 'vivid.css'):
        p = ASSETS / old
        if p.exists(): p.unlink()
    print('css', len(css), 'js', len(js_min), 'classes', len(cmap), 'vars', len(vmap))

if __name__ == '__main__':
    main()
