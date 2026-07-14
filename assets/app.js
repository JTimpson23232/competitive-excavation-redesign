/* Competitive Excavation - spec site interactions */
(function () {
  'use strict';

  /* ---- Mobile drawer ---- */
  var drawer = document.getElementById('drawer');
  document.addEventListener('click', function (e) {
    if (e.target.closest('[data-drawer-open]')) { drawer && drawer.classList.add('open'); document.body.style.overflow = 'hidden'; }
    if (e.target.closest('[data-drawer-close]') || e.target === drawer) { drawer && drawer.classList.remove('open'); document.body.style.overflow = ''; }
  });

  /* ---- Nav background on scroll ---- */
  var nav = document.querySelector('.nav');
  if (nav) {
    var onScroll = function () { nav.style.background = window.scrollY > 20 ? 'rgba(10,13,18,0.94)' : 'rgba(10,13,18,0.82)'; };
    window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
  }

  /* ---- Project filters ---- */
  var filters = document.querySelectorAll('.filter');
  if (filters.length) {
    filters.forEach(function (f) {
      f.addEventListener('click', function () {
        filters.forEach(function (x) { x.classList.remove('active'); });
        f.classList.add('active');
        var cat = f.dataset.f;
        document.querySelectorAll('[data-cat]').forEach(function (p) {
          p.style.display = (cat === 'all' || p.dataset.cat === cat) ? '' : 'none';
        });
      });
    });
  }

  /* ---- Demo forms (spec build: never actually submit) ---- */
  document.querySelectorAll('form.demo-form').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.checkValidity()) { form.reportValidity(); return; }
      var card = form.closest('.form-card') || form;
      card.innerHTML = '<div style="text-align:center;padding:22px 6px">' +
        '<div style="width:56px;height:56px;border-radius:50%;margin:0 auto 18px;display:grid;place-items:center;background:var(--accent-soft);border:1px solid rgba(240,120,45,.4);color:var(--accent-2)">' +
        '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><path d="M20 6L9 17l-5-5"/></svg></div>' +
        '<h3 style="font-family:\'Archivo Black\',sans-serif;font-size:22px;margin-bottom:8px">Thanks, got it.</h3>' +
        '<p style="color:var(--muted);font-size:14px;max-width:320px;margin:0 auto">This is a preview form. On the live site, this delivers straight to the office and someone follows up the same business day.</p></div>';
    });
  });

  /* ---- Scroll reveal ---- */
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12 });
  document.querySelectorAll('.reveal').forEach(function (el) { io.observe(el); });

  /* ---- Lightbox ---- */
  var items = Array.prototype.slice.call(document.querySelectorAll('[data-lb]'));
  if (items.length) {
    var lb = document.createElement('div');
    lb.className = 'lb';
    lb.innerHTML = '<span class="lb-close" data-lb-close>&times;</span>' +
      '<span class="lb-nav lb-prev" data-lb-prev>&#8249;</span>' +
      '<img alt=""><span class="lb-nav lb-next" data-lb-next>&#8250;</span>' +
      '<div class="lb-cap"></div>';
    document.body.appendChild(lb);
    var lbImg = lb.querySelector('img'), lbCap = lb.querySelector('.lb-cap');
    var group = items, idx = 0;      // group = the active set being cycled
    function show(i) {
      idx = (i + group.length) % group.length;
      var el = group[idx];
      var full = el.getAttribute('data-lb') || (el.querySelector('img') && el.querySelector('img').src);
      lbImg.src = full;
      lbCap.textContent = el.getAttribute('data-cap') || '';
    }
    function open(el) {
      var g = el.getAttribute('data-lb-group');
      group = g ? items.filter(function (x) { return x.getAttribute('data-lb-group') === g; }) : items;
      show(group.indexOf(el));
      lb.classList.add('open'); document.body.style.overflow = 'hidden';
    }
    function close() { lb.classList.remove('open'); document.body.style.overflow = ''; }
    items.forEach(function (el) { el.addEventListener('click', function () { open(el); }); });
    lb.addEventListener('click', function (e) {
      if (e.target.closest('[data-lb-close]') || e.target === lb) close();
      if (e.target.closest('[data-lb-next]')) show(idx + 1);
      if (e.target.closest('[data-lb-prev]')) show(idx - 1);
    });
    document.addEventListener('keydown', function (e) {
      if (!lb.classList.contains('open')) return;
      if (e.key === 'Escape') close();
      if (e.key === 'ArrowRight') show(idx + 1);
      if (e.key === 'ArrowLeft') show(idx - 1);
    });
  }
})();
