document.addEventListener('DOMContentLoaded', () => {
  const navbar = document.getElementById('navbar');
  const island = document.getElementById('island');
  const navLinks = document.getElementById('navLinks');

  // Navbar se oculta al bajar y aparece la isla dinámica
  let lastY = window.scrollY;
  const onScroll = () => {
    const y = window.scrollY;
    navbar.classList.toggle('scrolled', y > 20);
    const past = y > 400;
    navbar.classList.toggle('hidden', past && y > lastY);
    if (!past) navbar.classList.remove('hidden');
    island.classList.toggle('show', past && navbar.classList.contains('hidden'));
    if (past) navLinks.classList.remove('open');
    lastY = y;
  };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menú móvil
  document.getElementById('navToggle').addEventListener('click', () => navLinks.classList.toggle('open'));
  navLinks.querySelectorAll('a').forEach(a => a.addEventListener('click', () => navLinks.classList.remove('open')));

  // Sección activa en navbar e isla
  const links = [...document.querySelectorAll('.island a')].filter(l => l.hash && l.pathname === location.pathname);
  const secObs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      links.forEach(l => l.classList.toggle('active', l.hash === '#' + e.target.id));
    });
  }, { rootMargin: '-45% 0px -50% 0px' });
  ['inicio', 'creditos', 'ahorro', 'asociate', 'visa', 'agencias', 'nosotros']
    .forEach(id => { const el = document.getElementById(id); if (el) secObs.observe(el); });

  // Animaciones de entrada
  const revObs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target;
      setTimeout(() => el.classList.add('in'), +(el.dataset.delay || 0));
      revObs.unobserve(el);
    });
  }, { threshold: 0.15 });
  document.querySelectorAll('.reveal').forEach(el => revObs.observe(el));

  // Contadores
  const fmt = n => n.toLocaleString('en-US');
  const cntObs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el = e.target, end = +el.dataset.count, plain = 'plain' in el.dataset;
      const start = plain ? end - 35 : 0, t0 = performance.now(), dur = 1600;
      const tick = t => {
        const p = Math.min((t - t0) / dur, 1), v = Math.round(start + (end - start) * (1 - Math.pow(1 - p, 3)));
        el.textContent = plain ? v : fmt(v);
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
      cntObs.unobserve(el);
    });
  }, { threshold: 0.6 });
  document.querySelectorAll('[data-count]').forEach(el => cntObs.observe(el));

  // Carruseles (Swiper)
  if (window.Swiper) {
    new Swiper('.hero-swiper', {
      loop: true, effect: 'fade', speed: 900,
      autoplay: { delay: 4500, disableOnInteraction: false, pauseOnMouseEnter: true },
      pagination: { el: '.hero-pag', clickable: true },
      navigation: { nextEl: '.hero-next', prevEl: '.hero-prev' },
    });
    const cards = (sel, prev, next) => new Swiper(sel, {
      slidesPerView: 1.15, spaceBetween: 18, speed: 700, grabCursor: true,
      navigation: { nextEl: next, prevEl: prev },
      breakpoints: { 600: { slidesPerView: 2.2 }, 900: { slidesPerView: 3 }, 1150: { slidesPerView: 4 } },
    });
    cards('.prod-swiper', '.prod-prev', '.prod-next');
    cards('.ag-swiper', '.ag-prev', '.ag-next');
    new Swiper('.ben-swiper', {
      loop: true, slidesPerView: 1.3, spaceBetween: 18, speed: 800, grabCursor: true,
      autoplay: { delay: 3000, pauseOnMouseEnter: true, disableOnInteraction: false },
      pagination: { el: '.ben-pag', clickable: true },
      breakpoints: { 600: { slidesPerView: 2.3 }, 900: { slidesPerView: 3.3 }, 1150: { slidesPerView: 4 } },
    });
  }
});
