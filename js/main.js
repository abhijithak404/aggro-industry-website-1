// AgroSuite — site behaviour
(function () {
  var nav = document.querySelector('.nav');
  var toggle = document.querySelector('.nav__toggle');
  var menu = document.getElementById('menu');

  // Solid nav after the hero starts scrolling away
  function onScroll() { nav.classList.toggle('is-solid', window.scrollY > 40 || !menu.hidden); }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Mobile menu
  function setMenu(open) {
    menu.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    document.body.style.overflow = open ? 'hidden' : '';
    onScroll();
  }
  toggle.addEventListener('click', function () { setMenu(menu.hidden); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) { setMenu(false); toggle.focus(); } });

  var root = document.documentElement;
  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Hero headline: wrap each word so it can rise from behind a mask
  var hero = document.querySelector('[data-enter]');
  var h1 = hero && hero.querySelector('h1');
  if (h1 && !reduceMotion) {
    h1.setAttribute('aria-label', h1.textContent.trim());
    // a long dash also ends a word, so the line can break after it
    var wi = 0;
    h1.innerHTML = h1.textContent.trim().replace(/—(?=\S)/g, '—\u200b').split(/\s+/).map(function (w) {
      return w.split('\u200b').map(function (part) {
        return '<span class="wm" aria-hidden="true"><span class="wi" style="--i:' + (wi++) + '">' + part + '</span></span>';
      }).join('');
    }).join(' ');
  }
  var startHero = function () { if (hero) hero.classList.add('is-in'); };

  // Page loader: first page of a visit only. Waits for the hero photo and fonts
  // (at least 1.1 s so the logo can draw, at most 3 s), then slides away.
  var finished = false;
  var finish = function () {
    if (finished) return;
    finished = true;
    root.classList.add('is-loaded');
    try { sessionStorage.setItem('agro-seen', '1'); } catch (e) {}
    setTimeout(startHero, root.classList.contains('skip-loader') || reduceMotion ? 60 : 450);
  };
  if (root.classList.contains('skip-loader') || reduceMotion) {
    finish();
  } else {
    var bar = document.querySelector('.loader__bar i');
    var tasks = [], done = 0;
    var heroImg = document.querySelector('.hero__img');
    if (heroImg && !heroImg.complete) tasks.push(new Promise(function (r) { heroImg.addEventListener('load', r); heroImg.addEventListener('error', r); }));
    if (document.fonts && document.fonts.ready) tasks.push(document.fonts.ready);
    tasks.push(new Promise(function (r) { setTimeout(r, 1100); }));
    tasks.forEach(function (t) { t.then(function () { done++; if (bar) bar.style.setProperty('--p', done / tasks.length); }); });
    if (bar) bar.style.setProperty('--p', 0.15);
    Promise.all(tasks).then(function () { setTimeout(finish, 250); });
    setTimeout(finish, 3000);
  }

  // Content images: shimmer placeholder until each photo arrives, then fade it in
  [].forEach.call(document.querySelectorAll('main img:not(.hero__img), .phone img'), function (img) {
    if (img.complete && img.naturalWidth) return;
    img.classList.add('ld');
    var ok = function () { img.classList.add('is-loaded'); };
    img.addEventListener('load', ok);
    img.addEventListener('error', ok);
  });

  // Hero text drifts up and fades as the page scrolls away; scroll cue hides
  var heroIn = hero && hero.querySelector('.hero__in');
  var cue = document.querySelector('.scroll-cue');
  if (heroIn && !reduceMotion) {
    window.addEventListener('scroll', function () {
      var y = window.scrollY, h = hero.offsetHeight;
      if (y > h) return;
      heroIn.style.translate = '0 ' + (y * -0.25).toFixed(1) + 'px';
      heroIn.style.opacity = Math.max(0, 1 - y / (h * 0.7)).toFixed(3);
      if (cue) cue.classList.toggle('is-gone', y > 40);
    }, { passive: true });
  }

  // Statement: words light up as the section passes through the viewport
  var st = document.querySelector('[data-words]');
  if (st) {
    st.innerHTML = st.textContent.trim().split(/\s+/).map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' ');
    var words = st.querySelectorAll('.w');
    var light = function () {
      var r = st.getBoundingClientRect();
      var vh = window.innerHeight;
      var p = Math.min(1, Math.max(0, (vh * 0.85 - r.top) / (r.height + vh * 0.35)));
      var n = Math.round(p * words.length);
      words.forEach(function (w, i) { w.classList.toggle('on', i < n); });
    };
    if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
      window.addEventListener('scroll', light, { passive: true });
      light();
    }
  }


  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // ---------- Live mockups ----------
  // Tag list-like parts so they slide in one after another, then switch the mockup
  // "live" when it comes into view (or, on the home page, when its tab becomes active).
  var LIST = '.s-kpis > div, .s-list > div, .s-top, .kpis > div, .sched__row, .tbl tbody tr, .alert, .chip, ' +
             '.viz__row, .viz__total, .viz__line li, .p-head, .p-photo, .p-card, .p-field, .p-btn, .p-rate, .app__side span, .s-side span, .app__title, .tree__nodes';
  [].forEach.call(document.querySelectorAll('[data-live]'), function (box) {
    [].forEach.call(box.querySelectorAll(LIST), function (el, i) {
      el.classList.add('li');
      el.style.setProperty('--d', (0.15 + Math.min(i, 18) * 0.05).toFixed(2) + 's');
    });
  });
  var countUp = function (el) {
    if (!el.dataset.final) el.dataset.final = el.textContent;
    var txt = el.dataset.final, m = txt.match(/\d[\d,]*\.?\d*/);
    if (!m) return;
    var raw = m[0], num = parseFloat(raw.replace(/,/g, ''));
    var dec = (raw.split('.')[1] || '').length, comma = raw.indexOf(',') > -1;
    var pre = txt.slice(0, m.index), post = txt.slice(m.index + raw.length);
    if (reduce) { el.textContent = txt; return; }
    var t0 = performance.now(), dur = 1300;
    var tick = function (now) {
      var p = Math.min(1, (now - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      var v = (num * e).toFixed(dec);
      if (comma) v = Number(v).toLocaleString('en-US', { minimumFractionDigits: dec, maximumFractionDigits: dec });
      el.textContent = pre + v + post;
      if (p < 1 && el.dataset.run === String(t0)) requestAnimationFrame(tick);
    };
    el.dataset.run = String(t0);
    requestAnimationFrame(tick);
  };
  window.setLive = function (box, on) {
    if (!on) { box.classList.remove('is-live'); return; }
    if (box.classList.contains('is-live')) return;
    void box.offsetWidth; // restart transitions
    box.classList.add('is-live');
    [].forEach.call(box.querySelectorAll('.s-kpis b, .kpis b, .chip b, .viz__total b'), countUp);
  };
  if ('IntersectionObserver' in window) {
    var liveIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { window.setLive(en.target, true); liveIO.unobserve(en.target); }
      });
    }, { threshold: 0.3 });
    [].forEach.call(document.querySelectorAll('[data-live]'), function (box) {
      if (!box.closest('.scrolly')) liveIO.observe(box);
    });
  } else {
    [].forEach.call(document.querySelectorAll('[data-live]'), function (box) { box.classList.add('is-live'); });
  }

  // Home: scroll-pinned mockups. Scrolling through the section steps through the tabs;
  // clicking a tab (or arrow keys) jumps to it. On small screens it falls back to plain tabs.
  var scrolly = document.querySelector('.scrolly');
  var tablist = document.querySelector('.scrolly [role="tablist"]');
  if (tablist) {
    var tabs = [].slice.call(tablist.querySelectorAll('[role="tab"]'));
    var link = document.querySelector('.scrolly__link');
    var pinned = window.matchMedia('(min-width: 961px) and (min-height: 681px)');
    var current = -1;
    var select = function (i) {
      if (i === current) return;
      current = i;
      tabs.forEach(function (t, j) {
        var on = j === i;
        var panel = document.getElementById(t.getAttribute('aria-controls'));
        t.setAttribute('aria-selected', String(on));
        t.tabIndex = on ? 0 : -1;
        panel.classList.toggle('is-active', on);
        var dev = panel.querySelector('[data-live]');
        if (dev && window.setLive) window.setLive(dev, on);
        panel.setAttribute('aria-hidden', String(!on));
        if ('inert' in panel) panel.inert = !on;
        if (!on) t.querySelector('.tab__bar i').style.setProperty('--p', j < i ? 1 : 0);
      });
      if (link) {
        link.href = tabs[i].dataset.href;
        link.innerHTML = tabs[i].dataset.link + ' <i aria-hidden="true">→</i>';
      }
    };
    var progress = function () {
      if (!scrolly || !pinned.matches) return;
      var r = scrolly.getBoundingClientRect();
      var run = scrolly.offsetHeight - window.innerHeight;
      var p = Math.min(0.9999, Math.max(0, -r.top / run)) * tabs.length;
      var i = Math.floor(p);
      select(i);
      tabs[i].querySelector('.tab__bar i').style.setProperty('--p', (p - i).toFixed(3));
    };
    var jumpTo = function (i) {
      if (scrolly && pinned.matches) {
        var run = scrolly.offsetHeight - window.innerHeight;
        var top = scrolly.getBoundingClientRect().top + window.scrollY + run * (i + 0.05) / tabs.length;
        window.scrollTo({ top: top, behavior: reduce ? 'auto' : 'smooth' });
      }
      select(i);
    };
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { jumpTo(i); });
      t.addEventListener('keydown', function (e) {
        var n = e.key === 'ArrowRight' || e.key === 'ArrowDown' ? 1 : e.key === 'ArrowLeft' || e.key === 'ArrowUp' ? -1 : 0;
        if (!n) return;
        e.preventDefault();
        var next = (i + n + tabs.length) % tabs.length;
        jumpTo(next); tabs[next].focus();
      });
    });
    select(0);
    window.addEventListener('scroll', progress, { passive: true });
    window.addEventListener('resize', progress);
    progress();
  }

  if (!reduce) {
    // Device mockups lean toward the pointer
    [].forEach.call(document.querySelectorAll('[data-tilt]'), function (el) {
      el.addEventListener('pointermove', function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5;
        var y = (e.clientY - r.top) / r.height - 0.5;
        el.style.setProperty('--ry', (x * 10).toFixed(2) + 'deg');
        el.style.setProperty('--rx', (-y * 8).toFixed(2) + 'deg');
      });
      el.addEventListener('pointerleave', function () {
        el.style.setProperty('--ry', '0deg');
        el.style.setProperty('--rx', '0deg');
      });
    });

    // Reveal sections and their contents as they scroll into view, one after another
    var groups = [
      ['.head, .split__text, .scrolly__text, .statement__text, .cta .wrap > *', ''],
      ['.cards3 > *, .features > *, .benefits > *, .mods__list > *, .apps > *, .addons > *, .steps > *, .people > *, .footer__top > *', ''],
      ['.split__img, .contact__img', 'wipe'],
      ['.photos3 > *, .split__media:not(:has(.split__img)), .form', 'zoom'],
      ['.mosaic > *', 'zoom'],
      ['.mock:not(.scrolly) .devices', 'tilt']
    ];
    var targets = [];
    groups.forEach(function (g) {
      [].forEach.call(document.querySelectorAll(g[0]), function (el) {
        if (el.closest('.hero') || el.hasAttribute('data-reveal')) return;
        el.setAttribute('data-reveal', g[1]);
        var sibs = el.parentElement ? [].indexOf.call(el.parentElement.children, el) : 0;
        el.style.setProperty('--d', Math.min(sibs, 5) * 0.09 + 's');
        targets.push(el);
      });
    });
    if ('IntersectionObserver' in window) {
      // A wiped image starts fully clipped, which counts as invisible, so watch its container instead
      var watched = [];
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (!en.isIntersecting) return;
          if (en.target.hasAttribute('data-reveal')) en.target.classList.add('in');
          watched.forEach(function (p) { if (p[0] === en.target) p[1].classList.add('in'); });
          io.unobserve(en.target);
        });
      }, { rootMargin: '0px 0px -10% 0px', threshold: 0.12 });
      targets.forEach(function (el) {
        if (el.getAttribute('data-reveal') === 'wipe') { watched.push([el.parentElement, el]); io.observe(el.parentElement); }
        else io.observe(el);
      });
    } else {
      targets.forEach(function (el) { el.classList.add('in'); });
    }

    // Gentle parallax on the large background photos
    var para = [].slice.call(document.querySelectorAll('.hero__img, .cta > img'));
    var parallax = function () {
      var vh = window.innerHeight;
      para.forEach(function (img) {
        var r = img.parentElement.getBoundingClientRect();
        if (r.bottom < 0 || r.top > vh) return;
        var off = (r.top + r.height / 2 - vh / 2) * -0.12;
        img.style.translate = '0 ' + off.toFixed(1) + 'px';
      });
    };
    para.forEach(function (img) { img.style.scale = '1.15'; });
    window.addEventListener('scroll', parallax, { passive: true });
    parallax();
  }

  // Header hides while scrolling down and returns when scrolling up
  var lastY = window.scrollY;
  window.addEventListener('scroll', function () {
    var y = window.scrollY;
    nav.classList.toggle('is-hidden', y > lastY && y > 300 && menu.hidden && !nav.contains(document.activeElement));
    lastY = y;
  }, { passive: true });

  // Module tabs: open the group being read and highlight its module
  var modTabs = document.querySelector('.modtabs');
  if (modTabs && 'IntersectionObserver' in window) {
    var groupsEl = [].slice.call(modTabs.querySelectorAll('.modtabs__group'));
    var held = 0; // after a click, ignore the cards that scroll past on the way
    var mark = function (id) {
      groupsEl.forEach(function (g) {
        var hit = false;
        [].forEach.call(g.querySelectorAll('.modtabs__sub a'), function (a) {
          var on = a.getAttribute('href') === '#' + id;
          if (on) { hit = true; a.setAttribute('aria-current', 'true'); } else a.removeAttribute('aria-current');
        });
        if (hit && !g.classList.contains('is-open') && modTabs.scrollWidth > modTabs.clientWidth) {
          modTabs.scrollTo({ left: g.offsetLeft - 12, behavior: reduce ? 'auto' : 'smooth' });
        }
        g.classList.toggle('is-open', hit);
      });
    };
    mark(groupsEl[0].querySelector('.modtabs__sub a').getAttribute('href').slice(1));
    modTabs.addEventListener('click', function (e) {
      var a = e.target.closest('a');
      if (!a) return;
      held = Date.now() + 1200;
      mark(a.getAttribute('href').slice(1));
    });
    var modIO = new IntersectionObserver(function (entries) {
      if (Date.now() < held) return;
      entries.forEach(function (en) { if (en.isIntersecting) mark(en.target.id); });
    }, { rootMargin: '-25% 0px -70% 0px' });
    [].forEach.call(document.querySelectorAll('.mod'), function (m) { modIO.observe(m); });
  }

  // Reading progress bar
  var bar = document.querySelector('.progress');
  if (bar) {
    var prog = function () {
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.setProperty('--sp', max > 0 ? (window.scrollY / max).toFixed(4) : 0);
    };
    window.addEventListener('scroll', prog, { passive: true });
    window.addEventListener('resize', prog);
    prog();
  }

  if (!reduce && window.matchMedia('(hover: hover)').matches) {
    // Cards: glow follows the cursor
    [].forEach.call(document.querySelectorAll('.pcard, .feat'), function (c) {
      c.addEventListener('pointermove', function (e) {
        var r = c.getBoundingClientRect();
        c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
        c.style.setProperty('--my', (e.clientY - r.top) + 'px');
      });
    });
    // Buttons: gentle magnetic pull toward the cursor
    [].forEach.call(document.querySelectorAll('.btn'), function (b) {
      b.addEventListener('pointermove', function (e) {
        var r = b.getBoundingClientRect();
        var x = (e.clientX - r.left - r.width / 2) * 0.18, y = (e.clientY - r.top - r.height / 2) * 0.3;
        b.style.translate = x.toFixed(1) + 'px ' + y.toFixed(1) + 'px';
      });
      b.addEventListener('pointerleave', function () { b.style.translate = ''; });
    });
  }

  // Mockups outside the home scroll section straighten as they reach the middle of the screen
  if (!reduce) {
    var tilters = [].filter.call(document.querySelectorAll('[data-tilt]'), function (d) { return !d.closest('.scrolly'); });
    if (tilters.length) {
      var straighten = function () {
        var vh = window.innerHeight;
        tilters.forEach(function (d) {
          var r = d.getBoundingClientRect();
          if (r.bottom < 0 || r.top > vh) return;
          var k = Math.max(-1, Math.min(1, (r.top + r.height / 2 - vh / 2) / vh));
          d.style.setProperty('--st', (k * 16).toFixed(2) + 'deg');
          d.style.setProperty('--sy', (k * 60).toFixed(1) + 'px');
        });
      };
      window.addEventListener('scroll', straighten, { passive: true });
      straighten();
    }
  }

  // Demo form: validate, then hand off to the visitor's email app
  var form = document.getElementById('demo-form');
  if (form) form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = true;
    [['f-name', 'Please enter your name.'], ['f-email', 'Please enter a valid work email.']].forEach(function (f) {
      var input = document.getElementById(f[0]);
      var field = input.closest('.field');
      var bad = !input.value.trim() || (input.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(input.value));
      field.classList.toggle('has-err', bad);
      field.classList.remove('shake');
      if (bad) { void field.offsetWidth; field.classList.add('shake'); }
      field.querySelector('.err').textContent = bad ? f[1] : '';
      if (bad && ok) { input.focus(); ok = false; }
    });
    if (!ok) return;
    var d = new FormData(form);
    var body = 'Name: ' + d.get('name') + '\nEmail: ' + d.get('email') + '\nCompany: ' + (d.get('company') || '') + '\nCountry: ' + (d.get('country') || '') +
      '\nSystems: ' + d.getAll('system').join(', ') + '\n\n' + (d.get('message') || '');
    var btn = form.querySelector('[type="submit"]'), label = btn.querySelector('.btn__text');
    btn.classList.add('is-sending');
    if (label) label.textContent = 'Opening your email app…';
    setTimeout(function () { btn.classList.remove('is-sending'); if (label) label.textContent = 'Request a demo'; }, 2500);
    window.location.href = 'mailto:hello@agrosuite.example?subject=' + encodeURIComponent('Demo request') + '&body=' + encodeURIComponent(body);
  });
})();
