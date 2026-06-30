/* ══════════════════════════════════════════════════════════════
   COLLEGE ERP — PREMIUM INTERACTION ENGINE v2.0
   Tilt · Magnetic Buttons · Cinematic Transitions · Staggered Typing
   ══════════════════════════════════════════════════════════════ */
(function () {
  'use strict';
  var REDUCED = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ── 1. AURORA BACKGROUND INJECT ────────────────────────────── */
  function injectAurora() {
    if (document.querySelector('.aurora-bg')) return;
    var wrap = document.createElement('div');
    wrap.className = 'aurora-bg';
    wrap.innerHTML = '<span class="a1"></span><span class="a2"></span><span class="a3"></span>';
    document.body.insertBefore(wrap, document.body.firstChild);
  }

  function initMorph() {
    document.querySelectorAll('.stat-card').forEach(function (el) {
      el.classList.add('morph');
    });
  }

  /* ── 2. 3D TILT ON CARDS ────────────────────────────────────── */
  function initTilt() {
    if (REDUCED) return;
    var targets = document.querySelectorAll('.card, .stat-card');
    targets.forEach(function (el) {
      if (el.dataset.tiltInit) return;
      el.dataset.tiltInit = '1';
      el.classList.add('tilt-3d');
      if (!el.querySelector('.tilt-shine')) {
        var shine = document.createElement('div');
        shine.className = 'tilt-shine';
        if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
        el.appendChild(shine);
      }
      var rect, raf;
      el.addEventListener('mouseenter', function () { rect = el.getBoundingClientRect(); });
      el.addEventListener('mousemove', function (e) {
        if (raf) cancelAnimationFrame(raf);
        raf = requestAnimationFrame(function () {
          if (!rect) rect = el.getBoundingClientRect();
          var px = (e.clientX - rect.left) / rect.width;
          var py = (e.clientY - rect.top) / rect.height;
          var rx = (py - 0.5) * -8;
          var ry = (px - 0.5) * 8;
          el.style.transform = 'perspective(900px) rotateX(' + rx + 'deg) rotateY(' + ry + 'deg) translateY(-4px)';
          el.style.setProperty('--mx', (px * 100) + '%');
          el.style.setProperty('--my', (py * 100) + '%');
        });
      });
      el.addEventListener('mouseleave', function () {
        el.style.transform = '';
      });
    });
  }

  /* ── 3. MAGNETIC BUTTONS ────────────────────────────────────── */
  function initMagnetic() {
    if (REDUCED) return;
    var btns = document.querySelectorAll('.btn, .topbar-btn, .sidebar .nav-link');
    btns.forEach(function (el) {
      if (el.dataset.magInit) return;
      el.dataset.magInit = '1';
      el.classList.add('magnetic');
      var strength = 14;
      el.addEventListener('mousemove', function (e) {
        var r = el.getBoundingClientRect();
        var x = e.clientX - r.left - r.width / 2;
        var y = e.clientY - r.top - r.height / 2;
        el.style.transform = 'translate(' + (x / r.width * strength) + 'px,' + (y / r.height * strength) + 'px)';
      });
      el.addEventListener('mouseleave', function () { el.style.transform = ''; });
    });
  }

  /* ── 4. STAGGERED TYPING HEADER ─────────────────────────────── */
  function staggerType(el) {
    var text = el.textContent;
    el.textContent = '';
    el.classList.add('stagger-type');
    var frag = document.createDocumentFragment();
    text.split('').forEach(function (ch, i) {
      var span = document.createElement('span');
      span.textContent = ch === ' ' ? '\u00A0' : ch;
      span.style.animationDelay = (i * 0.035) + 's';
      frag.appendChild(span);
    });
    el.appendChild(frag);
  }
  function initStaggerType() {
    document.querySelectorAll('[data-stagger]').forEach(function (el) {
      if (el.dataset.staggerDone) return;
      el.dataset.staggerDone = '1';
      staggerType(el);
    });
  }

  /* ── 5. CINEMATIC PAGE TRANSITIONS ──────────────────────────── */
  function injectTransitionOverlay() {
    if (document.getElementById('page-transition')) return;
    var overlay = document.createElement('div');
    overlay.id = 'page-transition';
    overlay.innerHTML = '<div class="pt-mark"><i class="fas fa-graduation-cap"></i>&nbsp; College ERP</div>';
    document.body.appendChild(overlay);
  }
  function initTransitions() {
    injectTransitionOverlay();
    var overlay = document.getElementById('page-transition');
    document.addEventListener('click', function (e) {
      var a = e.target.closest('a');
      if (!a) return;
      var href = a.getAttribute('href');
      if (!href || href.startsWith('#') || href.startsWith('javascript:')) return;
      if (a.target === '_blank' || a.hasAttribute('download')) return;
      if (e.metaKey || e.ctrlKey || e.shiftKey) return;
      var url;
      try { url = new URL(href, window.location.href); } catch (err) { return; }
      if (url.origin !== window.location.origin) return;
      e.preventDefault();
      overlay.classList.add('active');
      setTimeout(function () { window.location.href = url.href; }, 320);
    });
    window.addEventListener('pageshow', function () { overlay.classList.remove('active'); });
  }

  /* ── INIT ────────────────────────────────────────────────────── */
  document.addEventListener('DOMContentLoaded', function () {
    injectAurora();
    initMorph();
    initTilt();
    initMagnetic();
    initStaggerType();
    initTransitions();
  });

  /* Re-scan for dynamically loaded content (HTMX/AJAX-style pages) */
  window.ERPEffects = { rescan: function () { initTilt(); initMagnetic(); initStaggerType(); } };
})();
