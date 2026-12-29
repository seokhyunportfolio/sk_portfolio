{
  const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(pointer:fine)').matches;

  // ---------- header: hide when scrolling down, show when scrolling up ----------
  const hdr = document.querySelector('.hdr');
  let lastY = scrollY;
  addEventListener('scroll', () => {
    const y = scrollY;
    if (hdr) hdr.classList.toggle('hide', y > lastY && y > 120);
    lastY = y;
  }, { passive: true });

  // ---------- music player (lives in the header and survives page changes) ----------
  const pl = document.querySelector('.player');
  if (pl) {
    const audio = new Audio(pl.dataset.src);
    audio.preload = 'none';
    const btn = pl.querySelector('button');
    const bar = pl.querySelector('.bar b');
    const icon = p => {
      btn.innerHTML = p
        ? '<svg viewBox="0 0 12 12"><rect x="2" y="1" width="3" height="10"/><rect x="7" y="1" width="3" height="10"/></svg>'
        : '<svg viewBox="0 0 12 12"><path d="M2 1l9 5-9 5z"/></svg>';
      btn.setAttribute('aria-label', p ? 'Pause music' : 'Play music');
    };
    icon(false);
    btn.addEventListener('click', () => {
      if (audio.paused) audio.play().then(() => icon(true)).catch(() => icon(false));
      else { audio.pause(); icon(false); }
    });
    audio.addEventListener('timeupdate', () => { if (audio.duration) bar.style.width = (audio.currentTime / audio.duration * 100) + '%'; });
    audio.addEventListener('ended', () => icon(false));
  }

  // ---------- per-page effects (run on load and after every page change) ----------
  let cleanups = [];
  let grows = [], pics = [], cols = [], stack = [], abt = null;

  const tick = () => {
    // about: portrait grows from a narrow strip to the middle third while the column lines close in on it
    if (abt) {
      const r = abt.sec.getBoundingClientRect(), u = abt.sec.offsetWidth / 1262;
      const p = innerWidth <= 700 || rm ? 1 : Math.min(1, Math.max(0, 1 - r.top / (abt.top0 * u)));
      const L = (a, b) => (a + (b - a) * p).toFixed(2);
      const w = 221 + (420 - 221) * p;
      abt.pic.style.setProperty('--w', w.toFixed(2));
      abt.pic.style.setProperty('--hh', (w * 398 / 299).toFixed(2));
      abt.pic.style.setProperty('--x', (631 - w / 2).toFixed(2));
      abt.l.style.setProperty('--x', L(18, 421));
      abt.r.style.setProperty('--x', L(1244, 841));
    }
    if (rm) return;
    const H = innerHeight;
    for (const el of grows) {
      const r = el.getBoundingClientRect();
      if (r.bottom < -50 || r.top > H + 50) continue;
      const p = Math.min(1, Math.max(0, (H - r.top) / (H * 0.9)));
      el.style.setProperty('--k', (1.25 - p * 0.25).toFixed(3));
    }
    for (const el of pics) {
      const r = el.getBoundingClientRect();
      if (r.bottom < -100 || r.top > H + 100) continue;
      // 1 = small at the bottom of the cell (row just entering), 0 = fills the cell
      const p = Math.min(1, Math.max(0, (r.top - H * 0.12) / (H * 0.8)));
      el.style.setProperty('--r', (p * p).toFixed(3));
      el.parentElement.style.setProperty('--t', (p * H * 0.22).toFixed(1));
    }
    // Work list: each row starts tucked under the row above and slides out as it rises
    if (stack.length && innerWidth > 700) {
      for (const el of stack) {
        const o = el._o || 0;
        const top = el.getBoundingClientRect().top + o; // position without the offset
        const n = Math.min(el.offsetHeight * 0.85, Math.max(0, (top - H * 0.41) * 0.32));
        if (Math.abs(n - o) > 0.2) { el._o = n; el.style.transform = n ? `translateY(${(-n).toFixed(1)}px)` : ''; }
      }
    }
    for (const el of cols) {
      const r = el.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (H * 0.25 - r.top) / H));
      el.style.setProperty('--k', (1 - p * 0.3).toFixed(3));
    }
  };
  addEventListener('scroll', () => requestAnimationFrame(tick), { passive: true });
  addEventListener('resize', tick);

  // spring follower: accelerates gently, then glides to a stop (ease in and out)
  const follower = (els, ks, D = 0.86) => {
    const st = els.map((_, i) => ({ x: 0, y: 0, vx: 0, vy: 0, k: ks[i] }));
    let tx = 0, ty = 0, raf = 0;
    const step = () => {
      let moving = false;
      els.forEach((el, i) => {
        const s = st[i];
        s.vx = (s.vx + (tx - s.x) * s.k) * D; s.vy = (s.vy + (ty - s.y) * s.k) * D;
        s.x += s.vx; s.y += s.vy;
        el.style.transform = `translate(${s.x.toFixed(1)}px, ${s.y.toFixed(1)}px)`;
        if (Math.abs(tx - s.x) + Math.abs(ty - s.y) + Math.abs(s.vx) + Math.abs(s.vy) > 0.2) moving = true;
      });
      raf = moving ? requestAnimationFrame(step) : 0;
    };
    return {
      st,
      to(x, y) { tx = x; ty = y; if (!raf) raf = requestAnimationFrame(step); },
      stop() { cancelAnimationFrame(raf); raf = 0; },
    };
  };

  function init(root) {
    cleanups.forEach(f => f()); cleanups = [];

    // fade-in on view
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    root.querySelectorAll('.fade').forEach(el => io.observe(el));
    cleanups.push(() => io.disconnect());
    // an element at the very bottom of a section starts pushed down by the fade and clipped by the section,
    // so the observer never sees it: fall back to its position while scrolling
    let pend = [...root.querySelectorAll('.fade')], fq = 0;
    const fcheck = () => { fq = 0; const lim = innerHeight * .92;
      pend = pend.filter(el => { if (el.classList.contains('in')) return false; if (el.getBoundingClientRect().top < lim) { el.classList.add('in'); io.unobserve(el); return false; } return true; });
      if (!pend.length) removeEventListener('scroll', fon); };
    const fon = () => { if (!fq) fq = requestAnimationFrame(fcheck); };
    addEventListener('scroll', fon, { passive: true }); setTimeout(fon, 600);
    cleanups.push(() => removeEventListener('scroll', fon));

    grows = [...root.querySelectorAll('.grow')];
    const abs = root.querySelector('.ab-photo');
    abt = abs ? { sec: abs, pic: abs.querySelector('.ab-pic'), l: abs.querySelector('.ab-l'), r: abs.querySelector('.ab-r'), top0: 429 } : null;
    pics = [...root.querySelectorAll('.list .pic')];
    cols = [...root.querySelectorAll('.col')];
    stack = [...root.querySelectorAll('.list.stack .row')];
    stack.forEach((el, i) => { el.style.position = 'relative'; el.style.zIndex = String(stack.length - i); });
    tick();

    // home: the face illustration follows the cursor
    const face = root.querySelector('.face');
    if (face && !rm && fine) {
      const f = follower([face], [0.006]);
      const hero = face.closest('section');
      hero.addEventListener('mousemove', e => {
        const r = face.getBoundingClientRect(), s = f.st[0];
        f.to(e.clientX - (r.left + r.width / 2 - s.x), e.clientY - (r.top + r.height / 2 - s.y));
      });
      hero.addEventListener('mouseleave', () => f.to(0, 0));
      cleanups.push(() => f.stop());
    }

    // footer: faces appear when the footer is in view and trail the cursor
    const ft = root.querySelector('.gft');
    if (ft) {
      const imgs = [...ft.querySelectorAll('.faces img')];
      const fo = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) ft.classList.add('seen'); }), { threshold: .25 });
      fo.observe(ft);
      cleanups.push(() => fo.disconnect());
      if (!rm && fine) {
        const f = follower(imgs, imgs.map((_, i) => 0.004 + 0.0012 * (3 - Math.abs(i - 3))));
        const row = ft.querySelector('.faces');
        ft.addEventListener('mousemove', e => {
          const r = row.getBoundingClientRect(), fr = ft.getBoundingClientRect();
          f.to((e.clientX - (r.left + r.width / 2)) * 0.6,
               Math.max(fr.top - r.top, Math.min(fr.bottom - r.bottom - 60, e.clientY - (r.top + r.height / 2))));
        });
        ft.addEventListener('mouseleave', () => f.to(0, 0));
        cleanups.push(() => f.stop());
      }
    }

    // figures count up from zero (in their own format) the first time they scroll into view
    const counts = [...root.querySelectorAll('.count')];
    if (counts.length && !rm) {
      const parse = el => {
        const t = el.textContent.trim(), m = t.match(/^([^\d]*)([\d,]*\.?\d+)(.*)$/);
        if (!m) return null;
        const dec = (m[2].split('.')[1] || '').length, comma = m[2].includes(',');
        return { pre: m[1], suf: m[3], to: parseFloat(m[2].replace(/,/g, '')), dec, comma, el };
      };
      const fmtN = (c, v) => {
        let s = v.toFixed(c.dec);
        if (c.comma) { const [a, b] = s.split('.'); s = a.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + (b ? '.' + b : ''); }
        return c.pre + s + c.suf;
      };
      const items = counts.map(parse).filter(Boolean);
      items.forEach(c => { c.el.textContent = fmtN(c, 0); });
      const run = c => {
        const t0 = performance.now(), dur = 1400;
        const step = t => { const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
          c.el.textContent = fmtN(c, c.to * e); if (p < 1) requestAnimationFrame(step); };
        requestAnimationFrame(step);
      };
      const cio = new IntersectionObserver(es => es.forEach(e => {
        if (!e.isIntersecting) return; cio.unobserve(e.target);
        const c = items.find(x => x.el === e.target); if (c) run(c);
      }), { rootMargin: '0px 0px -10% 0px' });
      items.forEach(c => cio.observe(c.el));
      cleanups.push(() => cio.disconnect());
    }

    // image carousels
    root.querySelectorAll('.car').forEach(car => {
      const tr = car.querySelector('.track');
      const cells = [...tr.children];
      const dots = [...car.querySelectorAll('.dots i')];
      let i = 0;
      // when there are fewer dots than cells, a dot stands for a share of the scroll distance
      const byPos = dots.length && dots.length !== cells.length;
      const maxS = () => Math.max(1, tr.scrollWidth - tr.clientWidth);
      const mark = () => {
        const k = byPos ? Math.round(tr.scrollLeft / maxS() * (dots.length - 1)) : i;
        dots.forEach((d, j) => d.classList.toggle('on', j === k));
      };
      const go = n => {
        i = (n + cells.length) % cells.length;
        tr.scrollTo({ left: cells[i].offsetLeft - tr.offsetLeft, behavior: rm ? 'auto' : 'smooth' });
        if (!byPos) mark();
      };
      dots.forEach((d, k) => d.addEventListener('click', () => {
        if (!byPos) return go(k);
        const left = k / Math.max(1, dots.length - 1) * maxS();
        tr.scrollTo({ left, behavior: rm ? 'auto' : 'smooth' });
      }));
      car.querySelector('[data-prev]').addEventListener('click', () => go(i - 1));
      car.querySelector('[data-next]').addEventListener('click', () => go(i + 1));
      tr.addEventListener('scroll', () => {
        let best = 0, bd = 1e9;
        cells.forEach((c, k) => { const d = Math.abs(c.offsetLeft - tr.offsetLeft - tr.scrollLeft); if (d < bd) { bd = d; best = k; } });
        i = best; mark();
      }, { passive: true });
      car.tabIndex = 0;
      car.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
    });

    // market carousel (text + image): the CTA is the only way to change market;
    // inside a market its images cross-fade on their own — first image 2.5s, then 1.5s each, looping
    root.querySelectorAll('.mcar').forEach(c => {
      const sl = [...c.querySelectorAll('.slide')], grps = [...c.querySelectorAll('.mim .grp')], dots = [...c.querySelectorAll('.dots i')];
      const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
      let i = 0, j = 0, timer = null, inView = false;
      const imgs = () => [...grps[i].querySelectorAll('img')];
      const show = n => { j = n; imgs().forEach((im, k) => im.classList.toggle('on', k === j)); };
      const stop = () => { clearTimeout(timer); timer = null; };
      const tick = () => {
        stop();
        if (still || !inView || imgs().length < 2) return;
        timer = setTimeout(() => { show((j + 1) % imgs().length); tick(); }, j === 0 ? 2500 : 1500);
      };
      const go = n => {
        i = (n + sl.length) % sl.length;
        [sl, grps, dots].forEach(g => g.forEach((s, k) => s.classList.toggle('on', k === i)));
        show(0); tick();
      };
      c.querySelector('[data-prev]').addEventListener('click', () => go(i - 1));
      c.querySelector('[data-next]').addEventListener('click', () => go(i + 1));
      const io = new IntersectionObserver(es => { inView = es[0].isIntersecting; inView ? tick() : stop(); });
      io.observe(c);
      cleanups.push(() => { io.disconnect(); stop(); });
    });

    // text carousels (NOAT verbal identity markets)
    root.querySelectorAll('.tcar').forEach(c => {
      const sl = [...c.querySelectorAll('.slide')];
      const dots = [...c.querySelectorAll('.dots i')];
      let i = 0;
      const go = n => { i = (n + sl.length) % sl.length; sl.forEach((s, k) => s.classList.toggle('on', k === i)); dots.forEach((d, k) => d.classList.toggle('on', k === i)); };
      c.querySelector('[data-prev]').addEventListener('click', () => go(i - 1));
      c.querySelector('[data-next]').addEventListener('click', () => go(i + 1));
      go(0);
    });

    // per-video playback speed (data-rate)
    root.querySelectorAll('video[data-rate]').forEach(v => {
      const r = parseFloat(v.dataset.rate) || 1;
      const set = () => { v.defaultPlaybackRate = r; v.playbackRate = r; };
      set(); v.addEventListener('loadedmetadata', set); v.addEventListener('play', set);
    });

    // videos: hero videos (autoplay) start as soon as the page opens;
    // every other video waits until it is scrolled into view, then plays (and pauses when it leaves)
    // Safari: set muted/inline as properties (not only attributes), start hero videos at once,
    // retry when data arrives, when the tab comes back, and on the first touch/scroll/key
    const heroes = [...root.querySelectorAll('video[autoplay]')];
    root.querySelectorAll('video').forEach(v => {
      v.muted = true; v.defaultMuted = true; v.playsInline = true;
      v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.setAttribute('webkit-playsinline', '');
      v.loop = true;
      v.addEventListener('ended', () => { v.currentTime = 0; v.play().catch(() => {}); });
    });
    const kick = () => heroes.forEach(v => { if (v.paused) { v.muted = true; v.play().catch(() => {}); } });
    heroes.forEach(v => {
      v.preload = 'auto';
      if (v.readyState === 0) v.load();
      ['loadedmetadata', 'loadeddata', 'canplay', 'stalled', 'suspend'].forEach(ev => v.addEventListener(ev, kick));
    });
    kick();
    requestAnimationFrame(kick);
    const evs = ['pointerdown', 'touchstart', 'scroll', 'keydown', 'mousemove'];
    const once = () => { kick(); if (heroes.every(v => !v.paused)) evs.forEach(ev => removeEventListener(ev, once)); };
    evs.forEach(ev => addEventListener(ev, once, { passive: true }));
    const vis = () => { if (!document.hidden) kick(); };
    document.addEventListener('visibilitychange', vis);
    addEventListener('pageshow', kick);
    cleanups.push(() => { evs.forEach(ev => removeEventListener(ev, once)); document.removeEventListener('visibilitychange', vis); removeEventListener('pageshow', kick); });

    const vio = new IntersectionObserver(es => es.forEach(e => {
      const v = e.target;
      if (e.isIntersecting) {
        if (v.preload === 'none') v.preload = 'auto';
        v.play().catch(() => {});
      } else if (!v.paused) v.pause();
    }), { rootMargin: '0px 0px -10% 0px' });
    root.querySelectorAll('video[autoplay], video[data-lazy]').forEach(v => vio.observe(v));

    // sound toggle on ad videos: they start muted, the small icon at the bottom right turns sound on
    const ON = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M2 6h2.5L8 3v10L4.5 10H2z" fill="currentColor"/><path d="M10.5 5.5a3.5 3.5 0 0 1 0 5M12.5 3.5a6.5 6.5 0 0 1 0 9"/></svg>';
    const OFF = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.3"><path d="M2 6h2.5L8 3v10L4.5 10H2z" fill="currentColor"/><path d="M10.5 6l4 4M14.5 6l-4 4"/></svg>';
    const snds = [...root.querySelectorAll('video[data-snd]')];
    snds.forEach(v => {
      const b = document.createElement('button');
      b.type = 'button'; b.className = 'snd'; b.setAttribute('aria-label', 'Turn sound on'); b.innerHTML = OFF;
      b.addEventListener('click', e => {
        e.preventDefault(); e.stopPropagation();
        const on = v.muted;
        snds.forEach(o => { if (o !== v && !o.muted) { o.muted = true; o._snd.innerHTML = OFF; o._snd.setAttribute('aria-label', 'Turn sound on'); } });
        v.muted = !on;
        if (on) v.play().catch(() => {});
        b.innerHTML = on ? ON : OFF; b.setAttribute('aria-label', on ? 'Turn sound off' : 'Turn sound on');
      });
      v._snd = b; v.parentNode.appendChild(b);
    });
    cleanups.push(() => vio.disconnect());
  }

  init(document);

  // ---------- page changes without reloading (keeps the music playing) ----------
  const site = document.querySelector('.site');
  const canSwap = location.protocol.startsWith('http') && 'fetch' in window && site && hdr;
  let busy = false;

  async function go(url, push) {
    if (busy) return;
    busy = true;
    try {
      // fade the current page out while the next one loads
      const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
      const body = () => [...site.children].filter(c => c !== hdr);
      const out = still ? Promise.resolve() : Promise.all(body().map(c =>
        c.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 320, easing: 'ease-in', fill: 'forwards' }).finished));
      const [res] = await Promise.all([fetch(url.href, { credentials: 'same-origin' }), out]);
      if (!res.ok) throw 0;
      const doc = new DOMParser().parseFromString(await res.text(), 'text/html');
      const nsite = doc.querySelector('.site');
      if (!nsite) throw 0;
      if (push) history.pushState({}, '', url.href);
      // relative links in the new page now resolve against the new address
      document.title = doc.title;
      const nstyle = doc.querySelector('head style'), ostyle = document.querySelector('head style');
      if (nstyle && ostyle) ostyle.textContent = nstyle.textContent;
      // header: take the new logo/menu (links and active item), keep the playing player
      const nh = nsite.querySelector('.hdr');
      if (nh) ['.logo', '.menu'].forEach(sel => { const a = hdr.querySelector(sel), b = nh.querySelector(sel); if (a && b) a.replaceWith(document.importNode(b, true)); });
      // swap everything else
      [...site.children].forEach(c => { if (c !== hdr) c.remove(); });
      [...nsite.children].forEach(c => { if (!c.classList.contains('hdr')) site.appendChild(document.importNode(c, true)); });
      hdr.classList.remove('hide');
      if (url.hash) { const t = document.getElementById(url.hash.slice(1)); if (t) t.scrollIntoView(); else scrollTo(0, 0); }
      else scrollTo(0, 0);
      lastY = scrollY;
      init(document);
      // fade the new page in
      if (!still) body().forEach(c => c.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 600, easing: 'ease-out' }));
    } catch (e) {
      location.href = url.href;
    } finally {
      busy = false;
    }
  }

  if (canSwap) {
    document.addEventListener('click', e => {
      if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const a = e.target.closest('a[href]');
      if (!a || a.target === '_blank' || a.hasAttribute('download')) return;
      const url = new URL(a.getAttribute('href'), location.href);
      if (url.origin !== location.origin || !/\.html$|\/$/.test(url.pathname)) return;
      if (url.pathname === location.pathname && url.hash) return; // same-page anchor
      e.preventDefault();
      go(url, true);
    });
    addEventListener('popstate', () => go(new URL(location.href), false));
  }
}
