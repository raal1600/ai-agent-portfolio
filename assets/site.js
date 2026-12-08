const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

const reveal = () => {
  const nodes = [...document.querySelectorAll('[data-reveal]')];
  if (reduceMotion || !('IntersectionObserver' in window)) {
    nodes.forEach((node) => node.classList.add('is-visible'));
    return;
  }
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    });
  }, { threshold: 0.16, rootMargin: '0px 0px -8% 0px' });
  nodes.forEach((node) => observer.observe(node));
};

// Slides: the step control scrolls the strip, the strip marks the current step, and the arrow keys move one step.
const setupSlides = () => {
  document.querySelectorAll('[data-slides]').forEach((slides) => {
    const track = slides.querySelector('.slide-track');
    const tabs = [...slides.querySelectorAll('.slide-tabs a')];
    if (!track || !tabs.length) return;
    const current = () => Math.round(track.scrollLeft / Math.max(1, track.clientWidth));
    // The slide being moved to, so that two quick key presses move two slides while the first is still animating.
    let wanted = null;
    let wantedAt = 0;
    const go = (index) => {
      wanted = Math.max(0, Math.min(index, tabs.length - 1));
      wantedAt = Date.now();
      track.scrollTo({ left: wanted * track.clientWidth, behavior: reduceMotion ? 'auto' : 'smooth' });
    };
    const from = () => (wanted !== null && Date.now() - wantedAt < 900 ? wanted : current());
    const mark = () => {
      const active = current();
      tabs.forEach((tab, index) => {
        if (index === active) tab.setAttribute('aria-current', 'true');
        else tab.removeAttribute('aria-current');
      });
      // A recording stops when its slide is no longer the one shown.
      [...track.children].forEach((slide, index) => { if (index !== active) slide.querySelector('video')?.pause(); });
      const list = tabs[active]?.closest('.slide-tabs');
      if (list) list.scrollTo({ left: tabs[active].offsetLeft - list.clientWidth / 2 + tabs[active].clientWidth / 2, behavior: 'auto' });
    };
    tabs.forEach((tab, index) => tab.addEventListener('click', (event) => { event.preventDefault(); go(index); }));
    track.addEventListener('keydown', (event) => {
      if (event.key === 'ArrowRight') { event.preventDefault(); go(from() + 1); }
      else if (event.key === 'ArrowLeft') { event.preventDefault(); go(from() - 1); }
    });
    let queued = false;
    track.addEventListener('scroll', () => {
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => { queued = false; mark(); });
    }, { passive: true });
  });
};

const setupThemeToggle = () => {
  const root = document.documentElement;
  const button = document.querySelector('[data-theme-toggle]');
  if (!button) return;
  const label = button.querySelector('[data-theme-label]');
  const show = () => { label.textContent = root.dataset.theme === 'light' ? 'Dark mode' : 'Light mode'; };
  button.addEventListener('click', () => {
    root.dataset.theme = root.dataset.theme === 'light' ? 'dark' : 'light';
    try { localStorage.setItem('theme', root.dataset.theme); } catch { /* the choice lasts for this page only */ }
    show();
  });
  show();
};

reveal();
setupSlides();
setupThemeToggle();
