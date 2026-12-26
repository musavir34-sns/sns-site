/* SNS Premium R02 · Türkçe ana sayfa davranışları (YEREL TASLAK). Harici istek, çerez veya ölçüm yok.
   0) Telefon kapağı: kur bandı + üst menü yüksekliği --pr-ust değişkenine yazılır (R04-03).
   1) Kapak: 7 sn'de bir geçiş; sekme gizli, kapak ekran dışında, menü/pencere açık, odak kapakta veya kullanıcı durdurduysa beklemede.
      Hareket azaltma tercihinde otomatik geçiş kapalı başlar. Oklar, ilerleme çizgileri, durdur/başlat ve yatay kaydırma.
   2) Hizmet kartları: tıklamayla altta bilgi alanı; tek detay açık; tekrar tıklama kapatır.
   3) Mali Mütalaa infografiği: <dialog> penceresi (kapat düğmesi, Escape, odak geri döner). */
(function () {
  'use strict';
  var kok = document.documentElement;
  // ---------- 1) kapak ----------
  var hero = document.querySelector('.pr-hero');
  if (hero) {
    // R04-03: kur bandı ve üst menünün gerçek yüksekliği (sayfa başındayken ölçülür); telefonda kapak yüksekliği bununla sınırlanır
    var ust = function () {
      if (window.scrollY > 2) return;
      var y = Math.ceil(hero.getBoundingClientRect().top + window.scrollY);
      if (y > 0 && y < 320) kok.style.setProperty('--pr-ust', y + 'px');
    };
    ust();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(ust);
    window.addEventListener('load', ust);
    window.addEventListener('resize', ust);
    window.addEventListener('orientationchange', ust);
    var slayt = [].slice.call(hero.querySelectorAll('.pr-slayt')), foto = [].slice.call(hero.querySelectorAll('.pr-shot')),
      bar = [].slice.call(hero.querySelectorAll('.pr-bar')), no = hero.querySelector('.pr-no'), dur = hero.querySelector('.pr-dur'),
      kontrol = hero.querySelector('.pr-kontrol'), ix = 0, zaman = null, gorunur = true, son = null;
    var azalt = window.matchMedia('(prefers-reduced-motion: reduce)');
    var durdu = azalt.matches;
    try { var k = localStorage.getItem('sns-kapak-dur'); if (k !== null) durdu = k === '1' || azalt.matches; } catch (x) {}
    var IKON_DUR = dur.innerHTML, IKON_BAS = '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="M6 4l13 8-13 8z"/></svg>';
    kontrol.hidden = false;
    function yukle() { foto.forEach(function (f) { if (f.dataset.src) { f.src = f.dataset.src; f.removeAttribute('data-src'); } }); }
    if (document.readyState === 'complete') setTimeout(yukle, 300); else window.addEventListener('load', function () { setTimeout(yukle, 300); });
    function engel() {
      return durdu || document.hidden || !gorunur || document.body.classList.contains('mm-acik') || !!document.querySelector('header.acik, .mm-item.acik, .pr-pencere[open]') ||
        hero.contains(document.activeElement) && document.activeElement !== document.body;
    }
    function zamanla() {
      clearTimeout(zaman);
      bar.forEach(function (b) { b.classList.remove('calis'); });
      dur.innerHTML = durdu ? IKON_BAS : IKON_DUR;
      dur.setAttribute('aria-label', durdu ? dur.dataset.bas : dur.dataset.dur);
      dur.setAttribute('aria-pressed', durdu ? 'true' : 'false');
      son = engel();
      if (son) return;
      void bar[ix].offsetWidth;
      bar[ix].classList.add('calis');
      zaman = setTimeout(function () { git(ix + 1); }, 7000);
    }
    function git(n) {
      ix = (n + slayt.length) % slayt.length;
      if (ix > 0) yukle();
      slayt.forEach(function (s, i) { s.classList.toggle('on', i === ix); });
      foto.forEach(function (f, i) { f.classList.toggle('on', i === ix); });
      bar.forEach(function (b, i) { b.classList.toggle('on', i === ix); if (i === ix) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current'); });
      no.textContent = '0' + (ix + 1);
      hero.setAttribute('data-s', String(ix + 1));
      zamanla();
    }
    bar.forEach(function (b, i) { b.addEventListener('click', function () { git(i); }); });
    hero.querySelector('.pr-onceki').addEventListener('click', function () { git(ix - 1); });
    hero.querySelector('.pr-sonraki').addEventListener('click', function () { git(ix + 1); });
    dur.addEventListener('click', function () { durdu = !durdu; try { localStorage.setItem('sns-kapak-dur', durdu ? '1' : '0'); } catch (x) {} zamanla(); });
    // yatay kaydırma: dikey sayfa hareketi bozulmaz (touch-action: pan-y)
    var bx = null, by = 0;
    hero.addEventListener('touchstart', function (e) { var t = e.touches[0]; bx = t.clientX; by = t.clientY; }, { passive: true });
    hero.addEventListener('touchend', function (e) {
      if (bx === null) return; var t = e.changedTouches[0], dx = t.clientX - bx, dy = t.clientY - by; bx = null;
      if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.3) git(ix + (dx < 0 ? 1 : -1));
    }, { passive: true });
    // durum değişince yeniden değerlendirilir (menü, pencere, odak, sekme, görünürlük); değişmediyse süre baştan başlamaz
    function denetle() { setTimeout(function () { if (engel() !== son) zamanla(); }, 0); }
    document.addEventListener('visibilitychange', denetle);
    hero.addEventListener('focusin', denetle);
    hero.addEventListener('focusout', denetle);
    document.addEventListener('click', denetle, true);
    document.addEventListener('keyup', denetle);
    window.addEventListener('scroll', denetle, { passive: true });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (g) { gorunur = g[0].intersectionRatio > 0.35; denetle(); }, { threshold: [0, 0.35, 0.6] }).observe(hero);
    if (azalt.addEventListener) azalt.addEventListener('change', function () { if (azalt.matches) { durdu = true; zamanla(); } });
    zamanla();
  }

  // ---------- 2) hizmet kartları ----------
  var kartlar = [].slice.call(document.querySelectorAll('.pr-kart')).map(function (a) {
    var b = document.createElement('button');
    b.type = 'button'; b.className = 'pr-kart'; b.innerHTML = a.innerHTML;
    b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', a.dataset.prD);
    a.replaceWith(b); return b;
  });
  kartlar.forEach(function (b) {
    b.addEventListener('click', function () {
      var ac = b.getAttribute('aria-expanded') !== 'true';
      kartlar.forEach(function (x) { var d = document.getElementById(x.getAttribute('aria-controls')); var o = ac && x === b; x.setAttribute('aria-expanded', o ? 'true' : 'false'); d.hidden = !o; });
      if (ac && window.innerWidth < 741) { var d = document.getElementById(b.getAttribute('aria-controls')); setTimeout(function () { d.scrollIntoView({ block: 'nearest', behavior: 'smooth' }); }, 60); }
    });
  });

  // ---------- 3) infografik penceresi ----------
  var pen = document.getElementById('pr-pencere'), ac = document.querySelector('[data-pr-buyut]');
  if (pen && ac && typeof pen.showModal === 'function') {
    var resim = pen.querySelector('img'), kapat = pen.querySelector('.pr-kapat');
    ac.addEventListener('click', function (e) {
      e.preventDefault();
      if (resim.dataset.src) { resim.src = resim.dataset.src; resim.removeAttribute('data-src'); }
      pen.showModal(); kapat.focus();
    });
    kapat.addEventListener('click', function () { pen.close(); });
    pen.addEventListener('click', function (e) { if (e.target === pen) pen.close(); });
    pen.addEventListener('close', function () { ac.focus(); });
  }
  kok.classList.add('pr-js');
})();
