/* VIZORA — مجلة مِرآة : حركة القالب */
(function () {
  'use strict';
  var animOff = /(\?|&)anim=off/.test(location.search);
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var burger = document.getElementById('burger'), nav = document.getElementById('nav');
  if (burger && nav) burger.addEventListener('click', function () { nav.classList.toggle('is-open'); });

  var reveals = [].slice.call(document.querySelectorAll('.reveal'));
  if (reveals.length) {
    if (animOff || reduce || !('IntersectionObserver' in window)) {
      reveals.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      document.documentElement.classList.add('reveal-armed');
      var io = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.05 });
      reveals.forEach(function (el) { io.observe(el); });
      window.addEventListener('load', function () {
        reveals.forEach(function (el) {
          if (el.getBoundingClientRect().top < window.innerHeight) el.classList.add('is-in');
        });
      });
    }
  }

  var form = document.getElementById('contactForm');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = true;
    [].slice.call(form.querySelectorAll('[required]')).forEach(function (f) {
      var v = (f.value || '').trim();
      var bad = !v || (f.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v));
      f.style.borderColor = bad ? '#c8322b' : '';
      if (bad) ok = false;
    });
    if (!ok) return;
    var m = document.getElementById('ok');
    if (m) m.style.display = 'block';
    form.reset();
  });
})();
