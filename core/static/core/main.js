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

// Lista desplegable tipo vidrio: reemplaza visualmente los <select> del formulario
// (el selector nativo de Android se ve negro en modo oscuro). El <select> real sigue enviándose.
document.addEventListener('DOMContentLoaded', () => {


  // "Abrir mi cuenta": elegir agencia y abrir el WhatsApp de su Atención al Cliente
  document.querySelectorAll('[data-abrir]').forEach((box) => {
    const btn = box.querySelector('.abrir-btn'), panel = box.querySelector('.abrir-panel');
    const sel = box.querySelector('select'), ir = box.querySelector('.abrir-ir');
    btn.addEventListener('click', () => { panel.hidden = false; btn.hidden = true; panel.querySelector('.gsel-btn')?.click(); });
    sel.addEventListener('change', () => {
      const ok = !!sel.value;
      ir.classList.toggle('is-off', !ok); ir.setAttribute('aria-disabled', String(!ok));
      if (!ok) { ir.href = '#'; return; }
      const ag = sel.options[sel.selectedIndex].text;
      ir.href = `https://wa.me/${sel.value}?text=` + encodeURIComponent(`Hola, quiero abrir una cuenta de ahorro en ${ag}.`);
      window.open(ir.href, '_blank', 'noopener');
    });
    ir.addEventListener('click', (e) => { if (ir.classList.contains('is-off')) { e.preventDefault(); panel.querySelector('.gsel-btn')?.click(); } });
  });
  // Asesores por agencia: mostrar el panel de la agencia elegida
  document.querySelectorAll('[data-asesores]').forEach((box) => {
    const sel = box.querySelector('select');
    sel.addEventListener('change', () => {
      box.querySelectorAll('.as-panel').forEach((p) => { p.hidden = p.dataset.ag !== sel.value; });
    });
  });
  document.querySelectorAll('.field select').forEach((sel) => {
    // El campo viene envuelto en <label>: se cambia a <div> para que los clics en la lista no vayan al select oculto
    const field = sel.closest('label.field');
    if (field) {
      const div = document.createElement('div');
      div.className = field.className;
      while (field.firstChild) div.appendChild(field.firstChild);
      field.replaceWith(div);
    }
    const wrap = document.createElement('div');
    wrap.className = 'gsel';
    sel.parentNode.insertBefore(wrap, sel);
    wrap.appendChild(sel);
    sel.tabIndex = -1;

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'gsel-btn';
    btn.setAttribute('aria-haspopup', 'listbox');
    if (sel.id) {
      const lbl = document.querySelector(`label[for="${sel.id}"]`);
      if (lbl) { lbl.htmlFor = ''; lbl.addEventListener('click', () => btn.focus()); }
    }
    const list = document.createElement('ul');
    list.className = 'gsel-list';
    list.setAttribute('role', 'listbox');
    wrap.append(btn, list);

    const items = [...sel.options].map((opt, i) => {
      const li = document.createElement('li');
      li.setAttribute('role', 'option');
      li.textContent = opt.text;
      li.addEventListener('click', () => { choose(i); close(); btn.focus(); });
      list.appendChild(li);
      return li;
    });
    let active = sel.selectedIndex;

    const render = () => {
      btn.textContent = sel.options[sel.selectedIndex]?.text || '';
      items.forEach((li, i) => {
        li.setAttribute('aria-selected', i === sel.selectedIndex);
        li.classList.toggle('active', i === active);
      });
    };
    const choose = (i) => { sel.selectedIndex = i; sel.dispatchEvent(new Event('change', { bubbles: true })); render(); };
    const open = () => { wrap.classList.add('open'); btn.setAttribute('aria-expanded', 'true'); active = sel.selectedIndex; render(); items[active]?.scrollIntoView({ block: 'nearest' }); };
    const close = () => { wrap.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); };

    sel.addEventListener('change', render); // también si el valor cambia desde código
    btn.addEventListener('click', () => (wrap.classList.contains('open') ? close() : open()));
    btn.addEventListener('keydown', (e) => {
      const isOpen = wrap.classList.contains('open');
      if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
        e.preventDefault();
        if (!isOpen) return open();
        active = (active + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
        render(); items[active].scrollIntoView({ block: 'nearest' });
      } else if ((e.key === 'Enter' || e.key === ' ') && isOpen) {
        e.preventDefault(); choose(active); close();
      } else if (e.key === 'Escape') close();
    });
    document.addEventListener('click', (e) => { if (!wrap.contains(e.target)) close(); });
    render();
  });
});

// Botón "Descargar": en iPhone/iPad lleva a App Store (o a la sección de la app si aún no está)
document.addEventListener('DOMContentLoaded', () => {
  const ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  if (!ios) return;
  document.querySelectorAll('[data-store]').forEach((a) => {
    a.href = a.dataset.ios;
    if (a.dataset.ios.startsWith('/')) a.removeAttribute('target');
  });
});

// Sin conexión: registra el service worker y avisa si se cae el internet
if ('serviceWorker' in navigator) addEventListener('load', () => navigator.serviceWorker.register('/sw.js').catch(() => {}));
(() => {
  const bar = document.createElement('div');
  bar.className = 'net-bar'; bar.setAttribute('role', 'status'); bar.hidden = true;
  document.addEventListener('DOMContentLoaded', () => document.body.appendChild(bar));
  const show = (on) => {
    bar.textContent = on ? 'Conexión restablecida' : 'Sin conexión a internet. Verificar datos o Wi-Fi.';
    bar.classList.toggle('ok', on); bar.hidden = false;
    clearTimeout(bar._t); if (on) bar._t = setTimeout(() => (bar.hidden = true), 2500);
  };
  addEventListener('offline', () => show(false));
  addEventListener('online', () => show(true));
})();
