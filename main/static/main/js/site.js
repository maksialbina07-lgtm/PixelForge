/* PixelForge — small progressive enhancements */
(function () {
  'use strict';

  // Mobile navigation
  const toggle = document.getElementById('menu-toggle');
  const nav = document.getElementById('main-nav');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      const open = nav.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Закрыть меню' : 'Открыть меню');
    });

    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) {
        nav.classList.remove('is-open');
        toggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // Sticky header shadow
  const header = document.getElementById('site-header');
  if (header) {
    const onScroll = function () {
      header.classList.toggle('is-scrolled', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Pricing period switch
  const billingButtons = Array.prototype.slice.call(document.querySelectorAll('[data-billing]'));
  if (billingButtons.length) {
    billingButtons.forEach(function (button) {
      button.addEventListener('click', function () {
        const period = button.getAttribute('data-billing');
        billingButtons.forEach(function (item) {
          item.classList.toggle('is-active', item === button);
        });
        document.querySelectorAll('[data-monthly][data-annual]').forEach(function (amount) {
          const value = amount.getAttribute(period === 'annual' ? 'data-annual' : 'data-monthly');
          if (value) amount.textContent = value;
        });
      });
    });
  }

  // Scroll reveal
  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const revealSelector = [
    '.section-head',
    '.card',
    '.step',
    '.template-card',
    '.testimonial',
    '.price-card',
    '.team-card',
    '.value-card',
    '.feature-showcase',
    '.stat',
    '.timeline-item',
    '.info-card',
    '.about-copy',
    '.about-visual',
    '.article-card',
    '.job-card',
    '.legal-content article'
  ].join(',');

  if (!reduceMotion && 'IntersectionObserver' in window) {
    const items = Array.prototype.slice.call(document.querySelectorAll(revealSelector));
    items.forEach(function (item, index) {
      item.classList.add('reveal');
      item.style.transitionDelay = Math.min(index % 4, 3) * 60 + 'ms';
    });

    const observer = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
          }
        });
      },
      { threshold: 0.08, rootMargin: '0px 0px -40px 0px' }
    );

    items.forEach(function (item) { observer.observe(item); });
  }

  // Smooth scroll for on-page anchors
  document.querySelectorAll('a[href^="#"]').forEach(function (link) {
    link.addEventListener('click', function (event) {
      const id = link.getAttribute('href');
      if (id.length < 2) return;
      const target = document.querySelector(id);
      if (!target) return;
      event.preventDefault();
      target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
    });
  });
})();
