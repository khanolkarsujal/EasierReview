/**
 * Easier Reviews landing page interactions
 * - Scroll reveal
 * - FAQ accordion
 * - Landing page CTAs (signup / login / demo)
 * - QR flow demo typing animation
 */

(() => {
  const prefersReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* -------------------- Scroll reveal -------------------- */
  const revealItems = Array.from(document.querySelectorAll('.reveal'));
  revealItems.forEach((el) => {
    if (!el.style.getPropertyValue('--delay')) {
      const group = el.closest('.hero-inner, .faq-list, .steps-list');
      if (group) {
        const siblings = Array.from(group.querySelectorAll(':scope > .reveal, :scope > .faq-item.reveal, :scope > .step-card.reveal'));
        const idx = siblings.indexOf(el);
        if (idx > 0) el.style.setProperty('--delay', `${Math.min(idx * 70, 280)}ms`);
      }
    }
  });

  if (prefersReduced) {
    revealItems.forEach((el) => el.classList.add('is-visible'));
  } else if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

    revealItems.forEach((el) => io.observe(el));
  } else {
    revealItems.forEach((el) => el.classList.add('is-visible'));
  }

  /* -------------------- FAQ accordion -------------------- */
  const toggles = Array.from(document.querySelectorAll('.faq-toggle'));

  function closePanel(toggle, panel) {
    toggle.setAttribute('aria-expanded', 'false');
    panel.style.maxHeight = '0px';
  }

  function openPanel(toggle, panel) {
    toggle.setAttribute('aria-expanded', 'true');
    panel.style.maxHeight = panel.scrollHeight + 'px';
  }

  toggles.forEach((toggle) => {
    const panelId = toggle.getAttribute('aria-controls');
    const panel = panelId ? document.getElementById(panelId) : null;
    if (!panel) return;

    panel.style.maxHeight = '0px';

    toggle.addEventListener('click', () => {
      const isOpen = toggle.getAttribute('aria-expanded') === 'true';

      toggles.forEach((other) => {
        if (other === toggle) return;
        const otherPanel = document.getElementById(other.getAttribute('aria-controls'));
        if (otherPanel && other.getAttribute('aria-expanded') === 'true') {
          closePanel(other, otherPanel);
        }
      });

      if (isOpen) {
        closePanel(toggle, panel);
      } else {
        openPanel(toggle, panel);
      }
    });
  });

  let resizeTimer;
  window.addEventListener('resize', () => {
    window.clearTimeout(resizeTimer);
    resizeTimer = window.setTimeout(() => {
      toggles.forEach((toggle) => {
        if (toggle.getAttribute('aria-expanded') === 'true') {
          const panel = document.getElementById(toggle.getAttribute('aria-controls'));
          if (panel) panel.style.maxHeight = panel.scrollHeight + 'px';
        }
      });
    }, 100);
  });

  /* -------------------- Phone mock step screens -------------------- */
  const phoneSteps = Array.from(document.querySelectorAll('.phone-step[data-screen]'));
  const phoneScreens = Array.from(document.querySelectorAll('.phone-screen[data-screen]'));
  const phoneFrame = document.querySelector('.phone-frame');

  function setPhoneScreen(index) {
    if (!phoneScreens.length) return;
    const max = phoneScreens.length;
    const safe = ((index % max) + max) % max;
    phoneScreens.forEach((screen, i) => {
      const active = i === safe;
      screen.classList.toggle('is-active', active);
      screen.hidden = !active;
    });
    phoneSteps.forEach((step, i) => {
      const active = i === safe;
      step.classList.toggle('is-active', active);
      step.setAttribute('aria-pressed', active ? 'true' : 'false');
    });
  }

  if (phoneScreens.length) {
    let currentScreen = 0;
    let timer = null;

    const stopAuto = () => { if (timer) { window.clearInterval(timer); timer = null; } };
    const startAuto = () => {
      if (prefersReduced || timer || phoneScreens.length < 2) return;
      timer = window.setInterval(() => {
        currentScreen = (currentScreen + 1) % phoneScreens.length;
        setPhoneScreen(currentScreen);
      }, 2600);
    };

    phoneSteps.forEach((step, i) => {
      step.addEventListener('click', () => {
        currentScreen = i;
        setPhoneScreen(currentScreen);
        stopAuto();
      });
    });

    setPhoneScreen(0);

    if (!prefersReduced && 'IntersectionObserver' in window && phoneFrame) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) { startAuto(); io.disconnect(); }
        });
      }, { threshold: 0.3 });
      io.observe(phoneFrame);
    } else if (!prefersReduced) {
      startAuto();
    }
  }

  /* -------------------- QR flow demo typing -------------------- */
  const queryEl = document.getElementById('typedQuery');
  const filtersEl = document.getElementById('demoFilters');
  const resultsEl = document.getElementById('demoResults');
  const demo = document.getElementById('searchDemo');

  const fullQuery = "Create a tracked QR for my Google review link";

  function showDemoResults() {
    if (filtersEl) {
      filtersEl.classList.remove('is-hidden');
      filtersEl.classList.add('is-visible');
    }
    if (resultsEl) {
      resultsEl.classList.remove('is-hidden');
      resultsEl.classList.add('is-visible');
    }
  }

  function hideDemoResults() {
    if (filtersEl) {
      filtersEl.classList.add('is-hidden');
      filtersEl.classList.remove('is-visible');
    }
    if (resultsEl) {
      resultsEl.classList.add('is-hidden');
      resultsEl.classList.remove('is-visible');
    }
  }

  async function typeQuery() {
    if (!queryEl) return;
    hideDemoResults();
    queryEl.textContent = '';

    const chars = Array.from(fullQuery);
    for (let i = 0; i < chars.length; i++) {
      queryEl.textContent += chars[i];
      const char = chars[i];
      let delay = 28 + Math.random() * 28;
      if (char === ' ') delay = 38 + Math.random() * 30;
      if (char === '.' || char === ',' ) delay = 120;
      await new Promise((r) => setTimeout(r, delay));
    }

    await new Promise((r) => setTimeout(r, 280));
    showDemoResults();
  }

  function startDemoWhenVisible() {
    if (!queryEl) return;

    if (prefersReduced) {
      queryEl.textContent = fullQuery;
      showDemoResults();
      return;
    }

    hideDemoResults();

    let started = false;
    const run = () => {
      if (started) return;
      started = true;
      typeQuery();

      setInterval(() => {
        typeQuery();
      }, 9000);
    };

    if (!demo || !('IntersectionObserver' in window)) {
      run();
      return;
    }

    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          run();
          io.disconnect();
        }
      });
    }, { threshold: 0.25 });

    io.observe(demo);
  }

  startDemoWhenVisible();

  /* -------------------- Smooth anchor offset for fixed nav -------------------- */
  function getNavOffset() {
    const nav = document.querySelector('.site-nav');
    return nav ? nav.offsetHeight + 24 : 90;
  }

  function scrollToHash(hash, behavior) {
    const id = hash.replace('#', '');
    if (!id) return;
    const target = document.getElementById(id);
    if (!target) return;
    const top = target.getBoundingClientRect().top + window.scrollY - getNavOffset();
    window.scrollTo({ top: Math.max(top, 0), behavior: behavior || 'smooth' });
  }

  document.addEventListener('click', (e) => {
    const link = e.target.closest('a[href^="#"]');
    if (!link) return;
    const hash = link.getAttribute('href');
    if (!hash || hash === '#') return;
    const target = document.getElementById(hash.slice(1));
    if (!target) return;
    e.preventDefault();
    history.pushState(null, '', hash);
    scrollToHash(hash, prefersReduced ? 'auto' : 'smooth');
  });

  if (window.location.hash) {
    setTimeout(() => scrollToHash(window.location.hash, 'auto'), 60);
  }
})();
