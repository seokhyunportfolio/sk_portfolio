"""Web 1.1: project-page content taken from the Figma "Web 1.1" frames (exported to build/web11/*.json).

Each page's details, title, intro, footer tagline and body sections are rebuilt from the export,
so the site follows Figma's 12-column grid (margin 20, gutter 20). Heroes and next-project links stay
as set in pages.py. Images Figma holds but the site doesn't have yet become grey placeholders named
after the file to drop into assets/ (see MISSING).
"""
import json, os, re
from media import MEDIA

HERE = os.path.dirname(__file__)
ROOT = os.path.dirname(HERE)

NODES = {'noat': '650:2250', 'threshold-network': '568:1455', 'imone-korean-bbq': '565:2026',
         'rok-army-summer': '565:2181', 'samsung-gamer-training': '565:2318', 'rood-collective': '565:2482',
         'itv-competition': '565:2644', 'g12-studios': '565:2792', 'posters': '565:2919'}
FOLDER = {'noat': 'noat', 'threshold-network': 'threshold', 'imone-korean-bbq': 'imone', 'rok-army-summer': 'rok',
          'samsung-gamer-training': 'samsung', 'rood-collective': 'rood', 'itv-competition': 'itv',
          'g12-studios': 'g12', 'posters': 'posters'}
# Figma layers that already exist in assets/
KNOWN = {'Screen recording': 'assets/threshold/screen.mp4', 'Coin Animation': 'assets/threshold/coin.mp4',
         'Threshold iPhone mockup': 'assets/threshold/mobile.mp4', 'Proof in numbers': 'assets/threshold/proof.mp4',
         'Illustration mockup (Figma)': 'threshold/n-illustration.jpg', 'Line illustration (Figma)': 'threshold/n-coins.jpg',
         'Roadmap / footer mockup (Figma)': 'threshold/n-hierarchy.jpg', 'Security section mockup (Figma)': 'threshold/n-btc.jpg',
         'tBTC flow diagram (Figma)': 'threshold/n-diagram.jpg', 'Kino': 'noat/kino.jpg'}
# readable file names for new NOAT layers
NOAT_NAMES = {'NOAT carousel motion': 'noat/carousel-motion.mp4', 'Pack in Trey': 'noat/pack-in-tray.jpg',
              '01 4': 'noat/hand-pack-wide.jpg', 'DTC Hero 4': 'noat/dtc-hero.jpg', 'DTC Hero 02': 'noat/dtc-hero-2.jpg',
              'Messaging': 'noat/dtc-messaging.jpg', 'DTC focus': 'noat/dtc-focus.jpg', '1 Pack Box': 'noat/box-1-pack.jpg',
              '5-10 Packs Box': 'noat/box-5-10-pack.jpg', '20 Pack Box': 'noat/box-20-pack.jpg',
              'Tall Window Decals': 'noat/window-decals.jpg', 'Wintergreen 7mg': 'noat/photo-wintergreen.jpg',
              'Posters': 'noat/photo-posters.jpg', 'Screenshot': 'noat/photo-screenshot.jpg', 'Pack Fashion': 'noat/photo-pack-fashion.jpg',
              'Metal display 4 shelf': 'noat/display-metal.jpg', 'Display on counter 02': 'noat/display-counter-2.jpg',
              'Display on counter 03': 'noat/display-counter-3.jpg', 'Orange Market': 'noat/pos-orange-market.jpg',
              'Leaflet': 'noat/pos-leaflet.jpg', 'IMG_0164': 'noat/pos-booth.jpg', 'Countermat': 'noat/pos-countermat.jpg'}

MISSING = {}
# copy that sticks under the header while its images scroll past (x range, y range, stop line), Figma px
STICKY = {('noat', '02 / Digiral design'): [(0, 600, 770, 1210, 2117), (1150, 1728, 2365, 2850, 4102), (0, 600, 4865, 5280, 6604)],
          ('noat', '03 / Retail & packaging'): [(0, 600, 6185, 6420, 7031)]}

def stick(slug, name, lines):
    for x0, x1, y0, y1, stop in STICKY.get((slug, name), ()):
        grp = []
        for ln in lines[:]:
            if ln.startswith('TX '):
                x, y = (float(v) for v in ln.split()[1].split(',')[:2])
                if x0 <= x < x1 and y0 <= y <= y1:
                    grp.append(ln); lines.remove(ln)
        if grp:
            top = min(float(l.split()[1].split(',')[1]) for l in grp)
            lines += [f'G {fmt(top)},{fmt(stop)}'] + grp + ['GE']
    return lines
# sections whose Figma bottom padding is 240 (reduced to 180 on the site)
PAD240 = {'threshold-network': ('14', '04', '06', '05'), 'imone-korean-bbq': ('Section 2', 'Section 3', 'Section 8'),
          'rok-army-summer': ('Section 7',), 'samsung-gamer-training': ('Section 4', 'Section 13'),
          'rood-collective': ('Section 3', 'Section 4', 'Section 5', 'Section 7'), 'itv-competition': ('Section 4',),
          'g12-studios': ('Section 2',), 'posters': ('Section 8',)}  # slug -> [file names still needed]

def fmt(n):
    return ('%.1f' % n).rstrip('0').rstrip('.')

def load():
    data = {}
    for f in sorted(os.listdir(os.path.join(HERE, 'web11'))):
        if f.startswith('b') and f.endswith('.json'):
            data.update(json.load(open(os.path.join(HERE, 'web11', f))))
    # Figma line separators (shift+enter) were lost in the export; restore them by matching the text
    key = lambda t: re.sub(r'\s+', ' ', t.replace('\u200b', '')).strip()
    fixes = {key(t): t for t in json.load(open(os.path.join(HERE, 'web11', 'linebreaks.json')))}
    def walk(items):
        for it in items:
            if it[0] == 'T' and key(it[5]) in fixes and fixes[key(it[5])] != it[5]:
                it[5] = fixes[key(it[5])]
                it[12] = 0 if it[12] else it[12]
            elif it[0] == 'C':
                walk(it[6])
    for page in data.values():
        for sec in page['secs']:
            walk(sec[4])
    return data

def slugify(s):
    return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def need(slug, name):
    if not os.path.exists(os.path.join(ROOT, 'assets', name)) and not (
            name.endswith('.mp4') and os.path.exists(os.path.join(ROOT, 'assets', name[:-4] + '-poster.jpg'))):
        MISSING.setdefault(slug, [])
        if name not in MISSING[slug]:
            MISSING[slug].append(name)

def asset_name(slug, label, video):
    """Figma layer name -> media for the spec: ('M', ref) or ('P', assets-relative file)."""
    m = re.search(r'312506_([0-9a-f]{20,32})', label)
    if m:
        hits = [k for k in MEDIA if k.startswith(m.group(1))]
        if len(hits) == 1:
            return 'M', '312506_' + hits[0]
    if label in KNOWN:
        v = KNOWN[label]
        return ('M', v) if v.startswith('assets/') else ('P', v)
    if '/' in label and label.endswith('.jpg'):
        return 'P', label
    vid = bool(video) or 'video' in label
    ad = re.search(r'\b((?:img|vv)\d+\.\d+[ab]?)', label) or re.search(r'(Hook\d+)', label)
    if slug == 'noat' and ad:
        name = f'noat/ads/{ad.group(1).lower().replace(".", "-")}' + ('.mp4' if vid else '.jpg')
    elif slug == 'noat' and (label in NOAT_NAMES or re.sub(r' \d$', '', label) in NOAT_NAMES):
        name = NOAT_NAMES.get(label) or NOAT_NAMES[re.sub(r' \d$', '', label)]
    else:
        base = re.sub(r' \d+$', '', label).strip()
        name = f'{FOLDER[slug]}/{slugify(base)}' + ('.mp4' if vid else '.jpg')
    return 'P', name

def media_line(slug, x, y, w, h, label, video, rad=0):
    kind, ref = asset_name(slug, label, video)
    b = f'{fmt(x)},{fmt(y)},{fmt(w)},{fmt(h)}'
    if kind == 'M':
        return f'M {b} {ref}' + (f' r={fmt(rad)}' if rad else '')
    need(slug, ref)
    return f'P {b} {ref}'

def text_line(it, dx=0, dy=0):
    _, x, y, w, h, s, fs, lh, ls, col, al, st = it[:12]
    single = '\n' not in s and h <= lh * 1.3
    if single and al == 'L':
        w += 8
    fam = 'M' if st in ('M', 'B') else 'R'
    align = {'L': 'left', 'C': 'center', 'R': 'right', 'J': 'justify'}.get(al, 'left')
    txt = s.replace('\u200b', '').replace('\n', '\\n')
    return f'TX {fmt(x+dx)},{fmt(y+dy)},{fmt(w)},{fmt(h)} {fam} {fmt(fs)} {fmt(lh)} {fmt(ls)} {col} {align} :: {txt}'

NDOTS = {389: 11, 821: 2, 2416: 2, 3554: 4, 4916: 5, 6056: 6, 305: 3, 3854: 5}  # NOAT: dot count per carousel in Figma

GROUPS = {  # tested-across-the-funnel carousels: (label top offset, gap between groups, label alignment)
    3554: (31, 40, 'r'), 6056: (32, 68, 'l')}

def gcar_line(slug, it):
    _, x, y, w, h, cells, bx, by = it
    lh, gap, align = GROUPS[y]
    groups = []
    for cw, lab in cells:
        stage, kind = re.match(r'(\w+) (video|static)', lab).groups()
        g = f'{stage} · {kind.capitalize()}'
        k, ref = asset_name(slug, lab, kind == 'video')
        need(slug, ref)
        if not groups or groups[-1][0] != g:
            groups.append((g, []))
        groups[-1][1].append(ref)
    side = 'l' if abs(bx - x) < 30 else 'r'
    nd = f' nd={NDOTS[y]}' if slug == 'noat' and y in NDOTS else ''
    return (f'GCAR {fmt(x)},{fmt(y - lh)},{fmt(w)},{fmt(by + 47 - y + lh)} gap={gap} igap=26 iw=308 ch={fmt(h)} lh={lh}{nd} '
            f'nt={fmt(by - (y + h))} side={side} align={align} :: ' + ' || '.join(f'{g}::{";".join(ns)}' for g, ns in groups))

def car_line(slug, it):
    _, x, y, w, h, cells, bx, by = it
    if y in GROUPS and slug == 'noat':
        return gcar_line(slug, it)
    names = []
    for cw, lab in cells:
        k, ref = asset_name(slug, lab, '· video' in lab)
        if k == 'M':  # carousels only take assets/ files
            ref = ref.replace('assets/', '')
        need(slug, ref)
        names.append(ref)
    side = 'l' if abs(bx - x) < 30 else 'r'
    nt = by - (y + h)
    nd = f' nd={NDOTS[y]}' if slug == 'noat' and y in NDOTS else ''
    return (f'CAR {fmt(x)},{fmt(y)},{fmt(w)},{fmt(by + 47 - y)} gap=20 ch={fmt(h)} nt={fmt(nt)} side={side}{nd} '
            f'cells={",".join(fmt(c[0]) for c in cells)} names={",".join(names)}')

def items(slug, its, out, dx=0, dy=0):
    for it in its:
        k = it[0]
        if k == 'T':
            out.append(text_line(it, dx, dy))
        elif k == 'I':
            out.append(media_line(slug, it[1] + dx, it[2] + dy, it[3], it[4], it[5], it[6], it[7]))
        elif k == 'R':
            _, x, y, w, h, fill, op, rad, stroke = it
            if (h <= 1.5 or w <= 1.5) and fill:
                out.append(f'L {fmt(x+dx)},{fmt(y+dy)},{fmt(w)},1 {fill}')
        elif k == 'S':
            out.append(car_line(slug, it))
        elif k == 'C':
            _, x, y, w, h, scroll, inner = it
            imgs = [i for i in inner if i[0] == 'I']
            if len(imgs) == 1:  # cropped image: fill the frame
                i = imgs[0]
                out.append(media_line(slug, x + dx, y + dy, w, h, i[5], i[6], i[7]))
                items(slug, [i2 for i2 in inner if i2[0] == 'T'], out, x + dx, y + dy)
            else:
                items(slug, inner, out, x + dx, y + dy)

# "What I did" lists that differ from the Figma export
WHAT_I_DID = {'noat': 'Brand Communication\nBrand Strategy\nPackaging & Retail Design\nArt Direction & Photography'}

def details(sec_items):
    cols = {}
    for it in sec_items:
        if it[0] == 'T' and it[1] < 580:
            cols.setdefault(it[1], []).append(it)
    out = []
    for x in sorted(cols):
        ts = sorted(cols[x], key=lambda t: t[2])
        col, lab = [], None
        for t in ts:
            if t[11] == 'M':
                lab = t[5]
            elif lab is not None:
                col.append((lab, t[5].replace('\u200b', ''))); lab = None
        out.append(col)
    return out

def title_parts(t):
    s, runs = t[5], t[12]
    if runs:
        a = s[:runs[0][0]].rstrip('\n')
        b = s[runs[0][0]:]
        return a, b.strip('\n')
    a, _, b = s.partition('\n')
    return a, b

def apply(PAGES):
    data = load()
    for slug, nid in NODES.items():
        P, D = PAGES[slug], data[nid]
        secs = D['secs']
        pt = next(s for s in secs if s[0] == 'Page title')
        ft = next(s for s in secs if s[0] == 'Page title (Footer)')
        P['details'] = details(pt[4])
        if slug in WHAT_I_DID:
            P['details'] = [[(k, WHAT_I_DID[slug] if k == 'What I did' else v) for k, v in col] for col in P['details']]
        big = [t for t in pt[4] if t[0] == 'T' and t[1] >= 580]
        ttl = next(t for t in big if t[6] > 40)
        P['title'] = title_parts(ttl)
        intro = next((t for t in big if t[6] < 20 and len(t[5]) > 120), None)
        if intro:
            P['intro'] = intro[5].replace('\u200b', '')
        fttl = next(t for t in ft[4] if t[0] == 'T' and t[6] > 40)
        P['title_short'], P['tagline'] = title_parts(fttl)
        lines = []
        i0, i1 = secs.index(pt), secs.index(ft)
        for s in secs[i0 + 1:i1]:
            bg = s[2] or D['bg']
            if s[0] in PAD240.get(slug, ()):  # 240 bottom spacing is now 180
                s[1] -= 60
            lines.append(f'S {fmt(s[1])} {bg}')
            if s[3]:
                c, w = s[3]
                ws = w if isinstance(w, list) else [w] * 4
                if ws[0]:
                    lines.append(f'L 0,0,1728,1 {c}')
                if ws[2]:
                    lines.append(f'L 0,{fmt(s[1]-1)},1728,1 {c}')
            sl = []
            items(slug, s[4], sl)
            lines += stick(slug, s[0], sl)
        P['body'] = '\n'.join(lines)
        P['figma'] = True
        P['page_bg'] = D['bg']
