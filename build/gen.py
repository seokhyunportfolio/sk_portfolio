"""Builds the static site from the page specs in pages.py.

Run:  python3 build/gen.py      (from the site folder)
"""
import html, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from pages import PAGES, ORDER, HOME, WORK, ABOUT, FACES
from media import MEDIA

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W_IMG = 'https://static.wixstatic.com/media/'
W_VID = 'https://video.wixstatic.com/video/'
FIG = 1262 / 1728  # Figma 1728 frame -> 1262 canvas

STY = {  # name: (family class, size, line-height, letter-spacing)
    'cap16': ('R', 16, 25.6, -.8), 'cap12': ('R', 12, 19.2, 0), 'h25': ('M', 25, 32.5, -1.25),
    'big130': ('M', 130, 117, -9.1), 'cap35': ('R', 35, 42, -1.75), 'lbl15': ('L', 15, 21, -.75),
    'lbl15n': ('L', 15, 21, 0), 'army15': ('M', 15, 24, -.75),
    # Figma styles, in Figma px (scaled on figma pages)
    'fl': ('M', 16, 20.8, -.16), 'fb': ('R', 16, 20.8, -.16), 'fb18': ('R', 18, 23.4, -.18),
}

def esc(s):
    return html.escape(s, quote=True)

def img_url(ref, w=1600):
    if ref.startswith('assets/'):
        return '{ROOT}' + ref
    if ref.startswith('W:'):
        f = ref[2:]
        if f.endswith('.gif'):
            return W_IMG + f
        ext = f.rsplit('.', 1)[-1]
        return f'{W_IMG}{f}/v1/fit/w_{w},h_{w},q_85,enc_auto/file.{ext}'
    return ref

def vid_url(ref):
    if ref.startswith('assets/'):
        return '{ROOT}' + ref
    v = ref[2:]
    return W_VID + (v if '/' in v else v + '/720p/mp4/file.mp4')

def fmt(n):
    return ('%.1f' % n).rstrip('0').rstrip('.')

def box(x, y, w, h, cls='', extra='', inner=''):
    return (f'<div class="a {cls}" style="--x:{fmt(x)};--y:{fmt(y)};--w:{fmt(w)};--hh:{fmt(h)};{extra}">'
            f'{inner}</div>')

def text_html(t):
    # inline links written as [label](url)
    out = esc(t).replace('\\n', '\n')
    out = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener">{m.group(1)}</a>', out)
    return out

def media_img(ref, alt='', lazy=True):
    return f'<img src="{img_url(ref)}" alt="{esc(alt)}"{" loading=\"lazy\"" if lazy else ""}>'

def media_vid(ref, poster=None, rate=None, eager=False, snd=False):
    """eager: hero videos start as soon as the page opens; the rest start when scrolled into view."""
    p = f' poster="{img_url(poster)}"' if poster else ''
    r = f' data-rate="{rate}"' if rate else ''
    play = ' autoplay preload="auto"' if eager else ' data-lazy preload="none"'
    sd = ' data-snd' if snd else ''
    return f'<video src="{vid_url(ref)}"{p}{r}{sd} muted loop playsinline{play}></video>'

def placeholder(x, y, w, h, name, fx=''):
    """Grey box. If assets/<name> exists the real image is used instead."""
    path = os.path.join(ROOT, 'assets', name)
    if name.endswith('.mp4') and not os.path.exists(path):
        pst = name[:-4] + '-poster.jpg'
        if os.path.exists(os.path.join(ROOT, 'assets', pst)):  # video still missing: show its still frame
            name, path = pst, os.path.join(ROOT, 'assets', pst)
    if os.path.exists(path):
        if name.endswith(('.mp4', '.webm')):
            pst = name.rsplit('.', 1)[0] + '-poster.jpg'
            pst = 'assets/' + pst if os.path.exists(os.path.join(ROOT, 'assets', pst)) else None
            return box(x, y, w, h, fx, inner=media_vid('assets/' + name, pst, snd=name.startswith('noat/ads/')))
        return box(x, y, w, h, fx, inner=f'<img src="{{ROOT}}assets/{name}" alt="" loading="lazy">')
    return box(x, y, w, h, 'ph', f'', inner='') .replace('class="a ph"', f'class="a ph {fx}" data-name="{esc(name)}"')

import re as _re
def resolve(name):
    """M-line media name -> ('I'|'V', ref, poster)."""
    if name.startswith('assets/'):
        if name.endswith(('.mp4', '.webm')):
            pst = name.rsplit('.', 1)[0] + '-poster.jpg'
            return 'V', name, pst if os.path.exists(os.path.join(ROOT, pst)) else None
        return 'I', name, None
    m = _re.search(r'312506_([0-9a-f]{32})', name)
    if m and m.group(1) in MEDIA:
        return MEDIA[m.group(1)]
    raise KeyError('unknown media ' + name)

def parse_sections(spec, figma=False, eager=False):
    """spec lines -> list of (h, bg, extra, [element html])"""
    secs = []
    cur = None
    k = FIG if figma else 1
    for raw in spec.strip('\n').split('\n'):
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if line == 'GE':  # end of a sticky text group
            g = cur.pop('grp')
            inner = ''.join(e for _, _, e in sorted(g['els'], key=lambda t: (round(t[0] / 8), t[1])))
            bh = max(y + h for y, _, _, h in [(t[0], t[1], t[2], t[3]) for t in g['hs']]) if g['hs'] else 0
            e = (f'<div class="a stk" style="--x:0;--y:{fmt(g["y0"])};--w:1262;--hh:{fmt(g["stop"] - g["y0"])}">'
                 f'<div class="stki" style="--bh:{fmt(bh)}">{inner}</div></div>')
            cur['els'].append((g['y0'], 0, e))
            continue
        kind, rest = line.split(' ', 1)
        if kind == 'G':  # G top,stop: following elements stick under the header until their bottom reaches stop
            y0, stop = (float(v) * k for v in rest.split(','))
            cur['grp'] = {'y0': y0, 'stop': stop, 'els': [], 'hs': []}
            continue
        if kind == 'S':
            parts = rest.split()
            if figma:
                top, h = 0, float(parts[0])
            else:
                top, h = map(float, parts[0].split(','))
            bg = parts[1] if len(parts) > 1 else 'transparent'
            lc = next((p[3:] for p in parts[2:] if p.startswith('lc=')), '')
            cur = {'top': top, 'h': h * k, 'bg': bg, 'lc': lc, 'els': []}
            secs.append(cur)
            continue
        txt = ''
        if ' :: ' in rest:
            rest, txt = rest.split(' :: ', 1)
        parts = rest.split()
        x, y, w, h = map(float, parts[0].split(','))
        y -= cur['top']
        x, y, w, h = x * k, y * k, w * k, h * k
        if cur.get('grp'):
            y -= cur['grp']['y0']
        args = parts[1:]
        fx = ' '.join(a[3:] for a in args if a.startswith('fx='))
        args = [a for a in args if not a.startswith('fx=')]
        if kind == 'T':
            st, color = args[0], args[1]
            align = args[2] if len(args) > 2 else 'left'
            fam, fs, lh, ls = STY[st]
            if figma:
                fs, lh, ls = fs * k, lh * k, ls * k
            cnt = ' count' if fs >= 80 and re.fullmatch(r'[+£$€−-]?\d[\d,]*(\.\d+)?[×x%kKmM]?', txt.strip()) else ''
            e = box(x, y, w, h, f't f {fam} {fx or "fade"}{cnt}',
                    f'--fs:{fmt(fs)};--lh:{fmt(lh)};--ls:{fmt(ls)};color:{color};text-align:{align}',
                    text_html(txt))
        elif kind == 'I':
            fit = ' fit-contain' if 'contain' in args else ''
            e = box(x, y, w, h, (fx or 'fade') + fit, inner=media_img(args[0], txt))
        elif kind == 'V':
            poster = next((a for a in args[1:] if a.startswith(('W:', 'assets/'))), None)
            rate = next((a[5:] for a in args if a.startswith('rate=')), None)
            e = box(x, y, w, h, '' if eager else (fx or 'fade'), inner=media_vid(args[0], poster, rate, eager=eager))
        elif kind == 'M':
            # M x,y,w,h name [contain] [r=radius] [fx=..] [poster=assets/..]
            mk, ref, pst = resolve(args[0])
            pst = next((a[7:] for a in args if a.startswith('poster=')), pst)
            fit = ' fit-contain' if 'contain' in args else ''
            rad = next((f'border-radius:calc({fmt(float(a[2:]) * k)}*var(--u));overflow:hidden' for a in args if a.startswith('r=')), '')
            fxc = '' if eager else (fx or 'fade')
            inner = media_vid(ref, pst, eager=eager) if mk == 'V' else media_img(ref, txt, lazy=not eager)
            e = box(x, y, w, h, fxc + fit, rad, inner)
        elif kind == 'TX':
            # TX x,y,w,h fam fs lh ls colour align :: text   (Figma px)
            fam, fs, lh, ls, color, align = args[0], float(args[1]), float(args[2]), float(args[3]), args[4], args[5]
            cnt = ' count' if fs >= 80 and re.fullmatch(r'[+£$€−-]?\d[\d,]*(\.\d+)?[×x%kKmM]?', txt.strip()) else ''
            e = box(x, y, w, h, f't f {fam} {fx or "fade"}{cnt}',
                    f'--fs:{fmt(fs * k)};--lh:{fmt(lh * k)};--ls:{fmt(ls * k)};color:{color};text-align:{align}',
                    text_html(txt))
        elif kind == 'BOX':
            rad = next((f';border-radius:calc({fmt(float(a[2:]) * k)}*var(--u))' for a in args if a.startswith('r=')), '')
            e = box(x, y, w, h, '', f'background:{args[0]}{rad}')
        elif kind == 'L':
            c = args[0] if args else (cur['lc'] or '#2f2f2f')
            e = box(x, y, w, h, 'vl' if w <= 2 else 'hl', f'--lc:{c};height:{"auto" if w > 2 else ""}')
        elif kind == 'P':
            e = placeholder(x, y, w, h, args[0], fx or 'fade')
        elif kind == 'A':
            href = args[0]
            e = (f'<a class="a btn fade" href="{href}" target="_blank" rel="noopener" style="--x:{fmt(x)};--y:{fmt(y)};--w:{fmt(w)};--hh:{fmt(h)};'
                 f'display:grid;place-items:center;border:1px solid currentColor;border-radius:99px;color:#f3f3f3;font-size:calc(16*var(--u))">{esc(txt)}</a>')
        elif kind in ('CAR', 'GCAR'):
            # CAR x,y,w,h gap=G cells=w1,w2,.. names=n1,n2,..
            # GCAR x,y,w,h gap=G igap=g iw=W ch=H lh=L align=l|r ... :: label::n1;n2;n3 || label::...   (cells are labelled groups)
            kv = dict(a.split('=', 1) for a in args)
            gap = float(kv.get('gap', 0)) * k
            ch = float(kv.get('ch', h / k)) * k
            if kind == 'CAR':
                ws = [float(v) * k for v in kv['cells'].split(',')]
                names = kv['names'].split(',')
                cells = ''.join(
                    f'<div class="cell" style="width:calc({fmt(cw)}*var(--u))">{placeholder(0,0,cw,ch,n).replace("class=\"a ", "class=\"a cellin ")}</div>'
                    for cw, n in zip(ws, names))
                n_cells = len(ws)
            else:
                iw, ig, lh = float(kv['iw']) * k, float(kv['igap']) * k, float(kv['lh']) * k
                groups = [g.split('::') for g in txt.split(' || ')]
                lab_st = f'--fs:{fmt(14*k)};--lh:{fmt(18.2*k)};--ls:{fmt(-.28*k)};color:#8a8a8a;height:calc({fmt(lh)}*var(--u));text-align:{"right" if kv.get("align") == "r" else "left"}'
                cells = ''
                for lab, ns in groups:
                    ns = ns.split(';')
                    gw = len(ns) * iw + (len(ns) - 1) * ig
                    imgs = ''.join(f'<div class="gi" style="width:calc({fmt(iw)}*var(--u))">{placeholder(0,0,iw,ch,n).replace("class=\"a ", "class=\"a cellin ")}</div>' for n in ns)
                    cells += (f'<div class="cell grp" style="width:calc({fmt(gw)}*var(--u));height:auto">'
                              f'<p class="f R glab" style="{lab_st}">{esc(lab)}</p>'
                              f'<div class="gim" style="gap:calc({fmt(ig)}*var(--u));height:calc({fmt(ch)}*var(--u))">{imgs}</div></div>')
                n_cells = len(groups)
            dots = ''.join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(int(kv.get('nd', n_cells)))) if kv.get('dots', '1') == '1' else ''
            side = f' side-{kv["side"]}' if 'side' in kv else ''
            if 'nt' in kv:  # Figma carousels: dots sit above Previous / Next
                nav = (f'<div class="navw" style="margin-top:calc({fmt((float(kv["nt"]) - 20) * k)}*var(--u))">'
                       f'{f"<div class=dots>{dots}</div>" if dots else ""}{nav_html()}</div>')
            else:
                nav = nav_html() + (f'<div class=dots>{dots}</div>' if dots else '')
            e = (f'<div class="a car fade{side}" style="--x:{fmt(x)};--y:{fmt(y)};--w:{fmt(w)};--hh:{fmt(h)};--gap:{fmt(gap)};--ch:{fmt(ch)}" aria-roledescription="carousel">'
                 f'<div class="track">{cells}</div>{nav}</div>')
        elif kind == 'MCAR':
            # MCAR x,y,w,h :: title::text::image || ...   (text column 330, image 723x850 beside it)
            slides = [[p.strip() for p in s.split('::')] for s in txt.split(' || ')]
            st = f'--fs:{fmt(18*k)};--lh:{fmt(23.4*k)};--ls:{fmt(-.18*k)};color:#2f2f2f'
            texts = ''.join(f'<div class="slide{" on" if i == 0 else ""}"><p class="f M" style="{st}">{esc(t)}</p>'
                            f'<p class="f R" style="{st};margin-top:calc({fmt(12*k)}*var(--u))">{esc(b)}</p></div>'
                            for i, (t, b, _) in enumerate(slides))
            # each market holds a group of images that cycle on their own; only the CTA changes market
            imgs = ''.join(f'<div class="grp{" on" if i == 0 else ""}">' + ''.join(
                f'<img class="{"on" if j == 0 else ""}" src="{{ROOT}}assets/{one}" alt="{esc(t)} ad {j + 1}" decoding="async">'
                for j, one in enumerate(im.split(','))) + '</div>' for i, (t, _, im) in enumerate(slides))
            dots = ''.join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(len(slides)))
            e = (f'<div class="a mcar fade" style="--x:{fmt(x)};--y:{fmt(y)};--w:{fmt(w)};--hh:{fmt(h)}">'
                 f'<div class="mtx" style="width:calc({fmt(330*k)}*var(--u))"><div class="slides">{texts}</div>{nav_html()}<div class="dots">{dots}</div></div>'
                 f'<div class="mim" style="left:calc({fmt(372*k)}*var(--u));width:calc({fmt(723.4*k)}*var(--u))">{imgs}</div></div>')
        elif kind == 'TCAR':
            slides = [s.split('::') for s in txt.split(' || ')]
            fam, fs, lh, ls = STY['fl']
            sl = ''.join(
                f'<div class="slide{" on" if i == 0 else ""}"><p class="f M" style="--fs:{fmt(16*k)};--lh:{fmt(20.8*k)};--ls:{fmt(-.16*k)};color:#2f2f2f">{esc(t.strip())}</p>'
                f'<p class="f R" style="--fs:{fmt(16*k)};--lh:{fmt(20.8*k)};--ls:{fmt(-.16*k)};color:#2f2f2f;margin-top:calc({fmt(12*k)}*var(--u))">{esc(b.strip())}</p></div>'
                for i, (t, b) in enumerate(slides))
            dots = ''.join(f'<i class="{"on" if i == 0 else ""}"></i>' for i in range(len(slides)))
            e = (f'<div class="a t tcar fade" style="--x:{fmt(x)};--y:{fmt(y)};--w:{fmt(w)};--hh:{fmt(h)}">{sl}'
                 f'{nav_html()}<div class="dots">{dots}</div></div>')
        else:
            raise ValueError(line)
        if cur.get('grp'):
            cur['grp']['els'].append((y, x, e)); cur['grp']['hs'].append((y, x, e, h))
        else:
            cur['els'].append((y, x, e))
    return secs

def nav_html():
    arr_l = '<svg width="14" height="8" viewBox="0 0 14 8" fill="none" stroke="currentColor"><path d="M14 4H1M4 1L1 4l3 3"/></svg>'
    arr_r = '<svg width="14" height="8" viewBox="0 0 14 8" fill="none" stroke="currentColor"><path d="M0 4h13M10 1l3 3-3 3"/></svg>'
    return (f'<div class="nav"><button type="button" data-prev aria-label="Previous">{arr_l}Previous</button>'
            f'<button type="button" data-next aria-label="Next">Next{arr_r}</button></div>')

def render_sections(secs):
    out = []
    for s in secs:
        els = ''.join(e for _, _, e in sorted(s['els'], key=lambda t: (round(t[0] / 8), t[1])))
        out.append(f'<section class="cv" style="--h:{fmt(s["h"])};background:{s["bg"]}">{els}</section>')
    return '\n'.join(out)

# ---------------- shared parts ----------------

def header(active, root):
    items = [('Work', f'{root}work.html'), ('About', f'{root}about.html'), ('Contact', f'{root}about.html#contact'),
             ('Linkedin', 'https://www.linkedin.com/in/seokhyun-yoon-873a29232/')]
    menu = ''.join(
        f'<a href="{h}"{" class=on" if n == active else ""}{" target=_blank rel=noopener" if h.startswith("http") else ""}>{n}</a>'
        for n, h in items)
    phrase = 'Design is a solution to a problem, and art is a question to a problem.'
    run = ''.join(f'<span>{phrase}<i aria-hidden="true"></i></span>' for _ in range(4))
    return f'''<header class="hdr">
<a class="logo" href="{root}index.html" aria-label="Home">{media_img("W:312506_602515b2c614433482e1e9016698f92d~mv2.png", "ky( )n", False)}</a>
<nav class="menu" aria-label="Main">{menu}</nav>
<div class="player" data-src="https://music.wixstatic.com/mp3/312506_1bdb24e55c25427da6280a6360641aa7.mp3"><button type="button" aria-label="Play music"></button><div class="bar"><b></b></div><div class="cov" style="background-image:url({img_url("W:312506_8aa161d42ee24b05b16e4e9330b5a6dc~mv2.jpeg", 200)})"></div></div>
</header>'''

def site_footer(root, faces):
    fimg = ''.join(f'<img src="{img_url(f, 400)}" alt="" style="left:calc({x}*var(--u));transition-delay:{i*40}ms">'
                   for i, (f, x) in enumerate(zip(faces, [149, 301, 440, 553, 666, 801, 949])))
    return f'''<footer class="gft">
<div class="cols3"><i style="left:calc(420*var(--u))"></i><i style="left:calc(841*var(--u))"></i></div>
<div class="faces" aria-hidden="true">{fimg}</div>
<a class="hi" href="{root}about.html#contact">Say Hi</a>
<nav class="links" aria-label="Footer"><a href="{root}work.html">Work</a><a href="{root}about.html">About</a><a href="{root}about.html#contact">Contact</a><a href="https://www.linkedin.com/in/seokhyun-yoon-873a29232/" target="_blank" rel="noopener">Linkedin</a></nav>
<div class="copy">© 2026 by Seokhyun Yoon.</div>
</footer>'''

import hashlib
VER = hashlib.md5((open(os.path.join(ROOT,'css/style.css')).read()+open(os.path.join(ROOT,'js/main.js')).read()).encode()).hexdigest()[:8]

def doc(title, body, root, page_bg='#fff', desc=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc or 'Seokhyun Yoon — London-based graphic designer: branding, UX/UI and motion.')}">
<link rel="icon" href="{img_url('W:312506_602515b2c614433482e1e9016698f92d~mv2.png', 64)}">
<link rel="stylesheet" href="{root}css/style.css?v={VER}">
<style>body{{--page-bg:{page_bg}}}</style>
</head>
<body>
<div class="site">
{body}
</div>
<script src="{root}js/main.js?v={VER}" defer></script>
</body>
</html>
'''

# ---------------- project pages ----------------

def detail_cols(cols):
    def col(items):
        return '<div>' + ''.join(f'<div><p class="lab">{esc(l)}</p><p class="val">{esc(v)}</p></div>' for l, v in items) + '</div>'
    return f'<div class="cols">{col(cols[0])}{col(cols[1])}</div>'

def project(slug, P, root='../'):
    dark = P.get('dark', False)
    pt_bg = '#2f2f2f' if dark else '#f7f7f7'
    pt_ink = '#f7f7f7' if dark else '#2f2f2f'
    hero = P['hero']
    hsec = parse_sections(f"S {hero.get('h', 1200)} {hero['bg']}\n" + hero.get('spec', ''), True, eager=True)[0]
    # hero fills the browser viewport: full-bleed media cover it, smaller media stay centred and scale with its height
    hh = float(hero.get('h', 1200))
    hspecs = [l.split() for l in hero.get('spec', '').split('\n') if l.strip()]
    hparts = []
    for (_, _, e), sp in zip(hsec['els'], hspecs):
        x, y, w, h = (float(v) for v in sp[1].split(','))
        if w >= 1728 - 1:
            e = e.replace('class="a ', 'class="a hfull ', 1)
        else:
            e = e.replace('class="a ', 'class="a hctr ', 1).replace('style="', f'style="--cx:{(x + w / 2) / 1728:.4f};--cy:{(y + h / 2) / hh:.4f};--hp:{h / hh:.4f};--ar:{w / h:.4f};', 1)
        hparts.append(e)
    hels = ''.join(hparts)
    t1, t2 = P['title']
    link = f'<a class="site-link" href="{P["link"]}" target="_blank" rel="noopener">Check the website here</a>' if P.get('link') else ''
    ni = os.path.join('assets', 'next', slug + '.jpg')
    nimg = f'<img class="npimg" src="{root}{ni}" alt="" loading="lazy">' if os.path.exists(os.path.join(ROOT, ni)) else ''
    body = f'''{header('', root)}
<main>
<section class="cv hero" style="--h:{fmt(hsec['h'])};background:{hero['bg']}">{hels}</section>
<section class="pt" style="--pt-bg:{pt_bg};--pt-ink:{pt_ink}"><div class="grid">
{detail_cols(P['details'])}
<div class="right"><h1 class="ttl"><span class="k">{esc(t1)}</span>\n<span class="g">{esc(t2)}</span></h1><p class="body13">{esc(P['intro'])}</p>{link}</div>
</div></section>
{render_sections(parse_sections(P['body'], P.get('figma', True)))}
<section class="fs" style="--pt-bg:{pt_bg};--pt-ink:{pt_ink}"><h2 class="ttl"><span class="k">{esc(P.get('title_short', t1))}</span>\n<span class="g">{esc(P['tagline'])}</span></h2>{detail_cols(P['details'])}</section>
</main>
<footer class="np">{nimg}<div class="scr" aria-hidden="true"></div><span class="lbl">Next Project</span>
<a class="nx" href="{P['next'][0]}.html"><b>{esc(P['next'][1])}</b><span>{esc(P['next'][2])}</span></a>
<div class="foot"><span>Designed by Seokhyun Yoon ©2026 All Rights Reserved</span><a href="{root}assets/resume.pdf" download="Seokhyun_Yoon_CV.pdf">Resume PDF ↓</a><a href="{root}assets/portfolio.pdf" download="Seokhyun_Yoon_Portfolio_2026.pdf">Portfolio PDF ↓</a></div>
</footer>'''
    body = body.replace('{ROOT}', root)
    return doc(f'{P["name"]} — Seokhyun Yoon', body, root, P.get('page_bg', pt_bg), P['intro'][:150])

# ---------------- home / work / about ----------------

ARROW = '<svg viewBox="0 0 30 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 8h28M21 1l7 7-7 7"/></svg>'

def list_rows(items, rh, pic, tx, yx, arrow_y, root):
    rows = []
    for i, it in enumerate(items, 1):
        P = PAGES[it['slug']]
        media = ''
        if it.get('vid'):
            media = media_vid(it['vid'], it.get('img'))
        elif it.get('img'):
            media = media_img(it['img'], P['name'])
        px, py, pw, ph = pic
        rows.append(f'''<a class="row" href="{root}projects/{it['slug']}.html" style="--rh:{rh};--tx:{tx};--yx:{yx};--px:{px};--py:{py};--pw:{pw};--ph:{ph}">
<span class="num cap">[ {i:02d} ]</span><span class="nm">{esc(it.get('label', P['name']))}</span>
<span class="arr" style="top:calc({arrow_y}*var(--u))" aria-hidden="true">{ARROW}</span>
<span class="pic{"" if media else " ph0"}{" blk" if it.get("blk") else ""}">{media or "<i></i>"}</span>
<span class="ty cap">[ Type ]<span class="sub">{esc(it['type'])}</span></span>
<span class="yr cap">[ Year ]<span class="sub">{esc(it['year'])}</span></span>
</a>''')
    return '\n'.join(rows)

def home():
    root = ''
    body = f'''{header('', root)}
<main>
<section class="cv" style="--h:798;background:#fff;border-bottom:.6px solid #2f2f2f">
{box(0, 216, 1262, 252, '', inner=media_vid('V:312506_5c826d49abf04eb28d26c940d5406e97', 'W:312506_5c826d49abf04eb28d26c940d5406e97f000.jpg', eager=True))}
<h1 style="position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)">ky( )n — Seokhyun Yoon, brand designer and 2D motion artist based in London</h1>
{box(571, 665, 118, 109, 'fit-contain face', inner=media_img('W:312506_704a09b36eca4ba79f89ecddec30fc5e~mv2.png', 'Illustrated self-portrait'))}
</section>
<section class="list" style="position:relative">
<div class="cols3"><i style="left:calc(420*var(--u))"></i><i style="left:calc(841*var(--u))"></i></div>
{list_rows(HOME, 560, (421, 0, 420, 560), 853, 1085, 98, root)}
</section>
</main>
{site_footer(root, FACES)}'''
    return doc('Seokhyun Yoon — Brand Designer & 2D Motion Artist', body, root)

def work():
    root = ''
    body = f'''{header('Work', root)}
<main>
<section class="cv" style="--h:299;border-bottom:.6px solid #2f2f2f">{box(40, 121, 1181, 117, 't f M fade', '--fs:130;--lh:117;--ls:-9.1;text-align:center', 'Work')}</section>
<section class="list stack" style="position:relative">
{list_rows(WORK, 202.7, (564, 13, 133, 177), 840, 1073, 128, root)}
</section>
</main>
{site_footer(root, FACES)}'''
    return doc('Work — Seokhyun Yoon', body, root)

def about():
    root = ''
    A = ABOUT
    contacts = ''.join(f'''<div style="position:relative;height:calc(85*var(--u));border-top:.6px solid #2f2f2f;text-align:center;padding-top:calc(10*var(--u))">
<p class="cap">[ {esc(l)} ]</p><p style="font-size:calc(25*var(--u));line-height:calc(32.5*var(--u));letter-spacing:calc(-1.25*var(--u))">{v}</p></div>'''
                       for l, v in A['contacts'])
    # Wix-style scroll interactions: title and tagline pin and get covered by what follows;
    # the two column lines close in on the portrait while it grows to the middle third; Contact pins under its rows
    body = f'''{header('About', root)}
<main class="about">
<section class="cv ab-pin" style="--h:299;border-bottom:.6px solid #2f2f2f;z-index:1">{box(40, 121, 1181, 117, 't f M fade', '--fs:130;--lh:117;--ls:-9.1;text-align:center', 'Behind the Work')}</section>
<section class="cv ab-pin" style="--h:130;border-bottom:.6px solid #2f2f2f;z-index:2">{box(158, 2, 946, 126, 't f R fade', '--fs:35;--lh:42;--ls:-1.75;text-align:center', A['tags'])}</section>
<section class="cv ab-photo" style="--h:1243;z-index:3">
{box(18, 0, 1, 1243, 'vl ab-l')}{box(1244, 0, 1, 1243, 'vl ab-r')}
{box(520.5, 0, 221, 294.2, 'grow ab-pic', inner=media_img(A['photo'], 'Seokhyun Yoon', False))}
{box(441, 600, 380, 563, 't f R fade', '--fs:16;--lh:25.6;--ls:-.8;text-align:center', A['bio'])}
</section>
<section id="contact" class="ab-contact">
<h2 class="f M ab-pin" style="--fs:130;--lh:117;--ls:-9.1;text-align:center;margin:0;padding:calc(25*var(--u)) 0 calc(18*var(--u));font-weight:400;border-top:.6px solid #2f2f2f;z-index:4">Contact</h2>
<div class="ab-rows">{contacts}<div style="height:calc(30*var(--u))"></div></div>
</section>
{site_footer(root, A['faces'])}
</main>'''
    return doc('About — Seokhyun Yoon', body, root)

def main():
    os.makedirs(os.path.join(ROOT, 'projects'), exist_ok=True)
    out = {'index.html': home(), 'work.html': work(), 'about.html': about()}
    for slug in ORDER:
        out[f'projects/{slug}.html'] = project(slug, PAGES[slug])
    for path, s in out.items():
        s = s.replace('{ROOT}', '' if '/' not in path else '../')
        with open(os.path.join(ROOT, path), 'w') as f:
            f.write(s)
    print('built', len(out), 'pages')

if __name__ == '__main__':
    main()
