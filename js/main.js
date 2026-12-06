{
  const rm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // header: hide when scrolling down, show when scrolling up
  const hdr = document.querySelector('.hdr');
  let lastY = scrollY;
  addEventListener('scroll', () => {
    const y = scrollY;
    if (hdr) hdr.classList.toggle('hide', y > lastY && y > 120);
    lastY = y;
  }, { passive: true });

  // music player in the header
  const pl = document.querySelector('.player');
  if (pl) {
    const audio = new Audio(pl.dataset.src);
    const btn = pl.querySelector('button');
    const bar = pl.querySelector('.bar b');
    const icon = p => btn.innerHTML = p
      ? '<svg viewBox="0 0 12 12"><rect x="2" y="1" width="3" height="10"/><rect x="7" y="1" width="3" height="10"/></svg>'
      : '<svg viewBox="0 0 12 12"><path d="M2 1l9 5-9 5z"/></svg>';
    icon(false);
    btn.addEventListener('click', () => {
      if (audio.paused) audio.play().then(() => icon(true)).catch(() => icon(false));
      else { audio.pause(); icon(false); }
    });
    audio.addEventListener('timeupdate', () => { if (audio.duration) bar.style.width = (audio.currentTime / audio.duration * 100) + '%'; });
    audio.addEventListener('ended', () => icon(false));
  }

  // fade-in on view
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
  document.querySelectorAll('.fade').forEach(el => io.observe(el));

  // scroll-linked image motion (Wix "grow" / "shrink" effects)
  const grows = [...document.querySelectorAll('.grow')];
  const pics = [...document.querySelectorAll('.list .pic')];
  const cols = [...document.querySelectorAll('.col')];
  const tick = () => {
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
    for (const el of cols) {
      const r = el.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (H * 0.25 - r.top) / H));
      el.style.setProperty('--k', (1 - p * 0.3).toFixed(3));
    }
  };
  addEventListener('scroll', () => requestAnimationFrame(tick), { passive: true });
  addEventListener('resize', tick);
  tick();

  // home: the face illustration follows the cursor
  const face = document.querySelector('.face');
  if (face && !rm && matchMedia('(pointer:fine)').matches) {
    let tx = 0, ty = 0, x = 0, y = 0, vx = 0, vy = 0, raf = 0;
    const K = 0.006, D = 0.86; // spring: accelerates gently, then glides to a stop (ease in and out)
    const home = () => { const r = face.getBoundingClientRect(); return { cx: r.left + r.width / 2 - x, cy: r.top + r.height / 2 - y }; };
    const step = () => {
      vx = (vx + (tx - x) * K) * D; vy = (vy + (ty - y) * K) * D;
      x += vx; y += vy;
      face.style.transform = `translate(${x.toFixed(1)}px, ${y.toFixed(1)}px)`;
      raf = Math.abs(tx - x) + Math.abs(ty - y) + Math.abs(vx) + Math.abs(vy) > 0.2 ? requestAnimationFrame(step) : 0;
    };
    const hero = face.closest('section');
    hero.addEventListener('mousemove', e => { const h = home(); tx = e.clientX - h.cx; ty = e.clientY - h.cy; if (!raf) raf = requestAnimationFrame(step); });
    hero.addEventListener('mouseleave', () => { tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(step); });
  }

  // footer: faces appear when the footer is in view and trail the cursor
  const ft = document.querySelector('.gft');
  if (ft) {
    const imgs = [...ft.querySelectorAll('.faces img')];
    new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) ft.classList.add('seen'); }), { threshold: .25 }).observe(ft);
    if (!rm && matchMedia('(pointer:fine)').matches) {
      const st = imgs.map((_, i) => ({ x: 0, y: 0, vx: 0, vy: 0, k: 0.004 + 0.0012 * (3 - Math.abs(i - 3)) }));
      let tx = 0, ty = 0, raf = 0;
      const step = () => {
        let moving = false;
        imgs.forEach((im, i) => {
          const s = st[i];
          s.vx = (s.vx + (tx - s.x) * s.k) * 0.86; s.vy = (s.vy + (ty - s.y) * s.k) * 0.86;
          s.x += s.vx; s.y += s.vy;
          im.style.transform = `translate(${s.x.toFixed(1)}px, ${s.y.toFixed(1)}px)`;
          if (Math.abs(tx - s.x) + Math.abs(ty - s.y) + Math.abs(s.vx) + Math.abs(s.vy) > 0.2) moving = true;
        });
        raf = moving ? requestAnimationFrame(step) : 0;
      };
      const row = ft.querySelector('.faces');
      ft.addEventListener('mousemove', e => {
        const r = row.getBoundingClientRect();
        tx = (e.clientX - (r.left + r.width / 2)) * 0.6;
        ty = Math.max(-r.top + ft.getBoundingClientRect().top, Math.min(ft.getBoundingClientRect().bottom - r.bottom - 60, e.clientY - (r.top + r.height / 2)));
        if (!raf) raf = requestAnimationFrame(step);
      });
      ft.addEventListener('mouseleave', () => { tx = 0; ty = 0; if (!raf) raf = requestAnimationFrame(step); });
    }
  }

  // image carousels
  document.querySelectorAll('.car').forEach(car => {
    const tr = car.querySelector('.track');
    const cells = [...tr.children];
    const dots = [...car.querySelectorAll('.dots i')];
    let i = 0;
    const go = n => {
      i = (n + cells.length) % cells.length;
      tr.scrollTo({ left: cells[i].offsetLeft - tr.offsetLeft, behavior: rm ? 'auto' : 'smooth' });
      dots.forEach((d, k) => d.classList.toggle('on', k === i));
    };
    car.querySelector('[data-prev]').addEventListener('click', () => go(i - 1));
    car.querySelector('[data-next]').addEventListener('click', () => go(i + 1));
    tr.addEventListener('scroll', () => {
      let best = 0, bd = 1e9;
      cells.forEach((c, k) => { const d = Math.abs(c.offsetLeft - tr.offsetLeft - tr.scrollLeft); if (d < bd) { bd = d; best = k; } });
      i = best; dots.forEach((d, k) => d.classList.toggle('on', k === i));
    }, { passive: true });
    car.tabIndex = 0;
    car.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') go(i - 1); if (e.key === 'ArrowRight') go(i + 1); });
  });

  // text carousels (NOAT verbal identity markets)
  document.querySelectorAll('.tcar').forEach(c => {
    const sl = [...c.querySelectorAll('.slide')];
    const dots = [...c.querySelectorAll('.dots i')];
    let i = 0;
    const go = n => { i = (n + sl.length) % sl.length; sl.forEach((s, k) => s.classList.toggle('on', k === i)); dots.forEach((d, k) => d.classList.toggle('on', k === i)); };
    c.querySelector('[data-prev]').addEventListener('click', () => go(i - 1));
    c.querySelector('[data-next]').addEventListener('click', () => go(i + 1));
    go(0);
  });

  // per-video playback speed (data-rate)
  document.querySelectorAll('video[data-rate]').forEach(v => {
    const r = parseFloat(v.dataset.rate) || 1;
    const set = () => { v.defaultPlaybackRate = r; v.playbackRate = r; };
    set(); v.addEventListener('loadedmetadata', set); v.addEventListener('play', set);
  });

  // keep muted looping videos playing only when visible
  const vio = new IntersectionObserver(es => es.forEach(e => { const v = e.target; if (e.isIntersecting) v.play().catch(() => {}); else v.pause(); }));
  document.querySelectorAll('video[autoplay]').forEach(v => vio.observe(v));
}
