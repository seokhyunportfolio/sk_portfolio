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
  const grows = [...document.querySelectorAll('.grow, .list .pic')];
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
    for (const el of cols) {
      const r = el.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, (H * 0.25 - r.top) / H));
      el.style.setProperty('--k', (1 - p * 0.3).toFixed(3));
    }
  };
  addEventListener('scroll', () => requestAnimationFrame(tick), { passive: true });
  addEventListener('resize', tick);
  tick();

  // footer "Say Hi" faces
  const ft = document.querySelector('.gft');
  if (ft) {
    const hi = ft.querySelector('.hi');
    const on = v => ft.classList.toggle('on', v);
    hi.addEventListener('mouseenter', () => on(true));
    hi.addEventListener('mouseleave', () => on(false));
    hi.addEventListener('focus', () => on(true));
    hi.addEventListener('blur', () => on(false));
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

  // keep muted looping videos playing only when visible
  const vio = new IntersectionObserver(es => es.forEach(e => { const v = e.target; if (e.isIntersecting) v.play().catch(() => {}); else v.pause(); }));
  document.querySelectorAll('video[autoplay]').forEach(v => vio.observe(v));
}
