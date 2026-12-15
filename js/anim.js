// Light reveal-on-scroll animations shared by every page.
(function(){
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) return;

  const SEL = [
    '.sec-head', '.head-row', '.trust-item', '.pcard', '.svc', '.step', '.rev', '.intl .wrap > *',
    '.ma-band .wrap > *', '.cta-box', '.consult-sec .wrap > *', '.gallery img',
    '.page-hero .wrap > *', '.pano', '.statement blockquote', '.st-img', '.two-col p', '.dom-head', '.dom',
    '.guarantee .wrap > *', '.vrow b', '.values-t p', '.faq .side', '.qa', '.end-cta .wrap > *',
    '.svc-row', '.fmt', '.qcard', '.nf-box',
    '.mast .kicker', '.mast h1', '.mast p', '.mast .tabs', '.post', '.topics .wrap > div', '.topic-links a',
    '.ct-hero .wrap > *', '.tile', '.ct-form', '.info',
    '.sl-head', '.sl-list li', '.h-steps h2', '.tl li', '.h-intl-card', '.h-rev .wrap > *',
    '.h-consult .wrap > *',
    '.art-hero .wrap > *', '.art-img', '.art-body > *', '.side-card', '.more-head', '.more-card',
    '.sp-hero-txt > *', '.sp-hero-img', '.sp-intro p', '.sp-incl', '.inc li', '.sp-why > *', '.gband .wrap > *', '.oth a',
    '.cy-areas', '.cy-card', '.cy-all', '.cy-other a',
    '.ft-top > *', 'footer .ft-grid > div'
  ].join(',');

  const els = [...document.querySelectorAll(SEL)];
  // Stagger siblings that share a parent
  const groups = new Map();
  els.forEach(el => {
    const p = el.parentElement, i = groups.get(p) || 0;
    groups.set(p, i + 1);
    el.style.setProperty('--rd', Math.min(i * 90, 450) + 'ms');
    el.classList.add('reveal');
  });

  const done = el => {
    // Hand the element back to its normal styles (hover effects etc.)
    el.classList.remove('reveal', 'in');
    el.style.removeProperty('--rd');
  };

  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      // Slider cards that start off to the side reveal together with their row
      const group = e.target.parentElement.classList.contains('track')
        ? [...e.target.parentElement.querySelectorAll(':scope > .reveal')]
        : [e.target];
      group.forEach(el => {
        io.unobserve(el);
        el.classList.add('in');
        const delay = parseInt(getComputedStyle(el).getPropertyValue('--rd')) || 0;
        setTimeout(() => done(el), delay + 900);
      });
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });

  els.forEach(el => io.observe(el));

  // Replay a quick fade for elements that reappear (used by the page filters)
  window.mgReplay = list => list.forEach((el, i) => {
    el.animate(
      [{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }],
      { duration: 450, delay: i * 70, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }
    );
  });
})();
