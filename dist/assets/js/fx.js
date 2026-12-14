/* KAME GROUP — effets fluides des pages publiques :
   menus déroulants, en-tête au défilement, phrase qui s'allume, lignes de progression,
   lumière qui suit la souris, panneau de détail des outils, onglets. */
(function () {
  'use strict';

  var root = document.documentElement;
  if (!document.body.classList.contains('pub')) return;
  var reduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var finePointer = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  function all(sel, scope) { return Array.prototype.slice.call((scope || document).querySelectorAll(sel)); }

  /* ---------- Menus déroulants : survol, clic, clavier ; ils se ferment dès qu'on clique ailleurs ou qu'on défile ---------- */
  var drops = all('.nav-item[data-drop]');
  var openItem = null, openedByHover = false, scrollAtOpen = 0, openTimer = null, closeTimer = null;

  function setOpen(item, open) {
    if (!item) return;
    item.classList.toggle('is-open', open);
    var btn = item.querySelector('.nav-trigger');
    if (btn) btn.setAttribute('aria-expanded', String(open));
    if (open) { openItem = item; scrollAtOpen = window.scrollY; }
    else if (openItem === item) { openItem = null; openedByHover = false; }
  }
  function closeAll(except) { drops.forEach(function (d) { if (d !== except) setOpen(d, false); }); }

  drops.forEach(function (item) {
    var btn = item.querySelector('.nav-trigger');
    var panel = item.querySelector('.nav-panel');
    if (!btn || !panel) return;
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      clearTimeout(openTimer);
      var isOpen = item.classList.contains('is-open');
      // Un menu ouvert au survol reste ouvert au premier clic ; le clic suivant le ferme
      if (isOpen && openedByHover) { openedByHover = false; return; }
      closeAll(item);
      setOpen(item, !isOpen);
    });
    if (finePointer) {
      item.addEventListener('pointerenter', function (e) {
        if (e.pointerType !== 'mouse') return;
        clearTimeout(closeTimer); clearTimeout(openTimer);
        if (item.classList.contains('is-open')) return;
        openTimer = setTimeout(function () { closeAll(item); setOpen(item, true); openedByHover = true; }, openItem ? 0 : 80);
      });
      item.addEventListener('pointerleave', function (e) {
        if (e.pointerType !== 'mouse') return;
        clearTimeout(openTimer);
        closeTimer = setTimeout(function () { setOpen(item, false); }, 240);
      });
    }
    btn.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault(); closeAll(item); setOpen(item, true);
        var first = panel.querySelector('a'); if (first) first.focus();
      }
    });
    panel.addEventListener('keydown', function (e) {
      var links = all('a', panel), i = links.indexOf(document.activeElement);
      if (e.key === 'ArrowDown') { e.preventDefault(); links[(i + 1) % links.length].focus(); }
      if (e.key === 'ArrowUp') { e.preventDefault(); if (i <= 0) btn.focus(); else links[i - 1].focus(); }
    });
    item.addEventListener('focusout', function (e) { if (!item.contains(e.relatedTarget)) setOpen(item, false); });
    panel.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(item, false); });
  });
  document.addEventListener('pointerdown', function (e) { if (openItem && !openItem.contains(e.target)) closeAll(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && openItem) { var b = openItem.querySelector('.nav-trigger'); closeAll(); if (b) b.focus(); }
  });

  /* ---------- Phrase du constat : les mots s'allument pendant le défilement ---------- */
  var lits = [];
  if (!reduced) {
    all('[data-lit]').forEach(function (el) {
      var words = [];
      (function walk(node) {
        Array.prototype.slice.call(node.childNodes).forEach(function (n) {
          if (n.nodeType === 3) {
            var frag = document.createDocumentFragment();
            n.textContent.split(/(\s+)/).forEach(function (part) {
              if (!part) return;
              if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
              var w = document.createElement('span'); w.className = 'lw'; w.textContent = part;
              frag.appendChild(w); words.push(w);
            });
            n.parentNode.replaceChild(frag, n);
          } else if (n.nodeType === 1) { walk(n); }
        });
      })(el);
      lits.push({ el: el, words: words });
    });
  }
  function updateLit(vh) {
    lits.forEach(function (d) {
      var r = d.el.getBoundingClientRect();
      var p = Math.max(0, Math.min(1, (vh * 0.85 - r.top) / (vh * 0.45)));
      var n = Math.round(p * d.words.length);
      d.words.forEach(function (w, i) { w.classList.toggle('on', i < n); });
    });
  }

  /* ---------- Lignes qui se remplissent (constat, étapes) ---------- */
  var progs = all('[data-progress]');
  function updateProgress(vh) {
    progs.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (!r.height || r.bottom < -200 || r.top > vh + 200) return;
      var p = Math.max(0, Math.min(1, (vh * 0.78 - r.top) / r.height));
      el.style.setProperty('--p', p.toFixed(3));
    });
  }
  if (reduced) progs.forEach(function (el) { el.style.setProperty('--p', '1'); });

  /* ---------- En-tête : ombre légère et barre de lecture ---------- */
  var header = document.querySelector('.site-header');
  var bar = header && header.querySelector('.scroll-progress');
  var ticking = false;
  function frame() {
    ticking = false;
    var y = window.scrollY, vh = window.innerHeight;
    if (header) header.classList.toggle('is-scrolled', y > 8);
    if (bar) {
      var max = root.scrollHeight - vh;
      bar.style.setProperty('--sp', max > 0 ? Math.min(1, y / max).toFixed(4) : '0');
    }
    if (openItem && Math.abs(y - scrollAtOpen) > 40) closeAll();
    if (!reduced) { updateLit(vh); updateProgress(vh); }
  }
  function onScroll() { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);
  onScroll();

  /* ---------- Lumière qui suit la souris sur les cartes ---------- */
  if (finePointer && !reduced) {
    document.addEventListener('pointermove', function (e) {
      var card = e.target.closest && e.target.closest('.spot');
      if (!card) return;
      var r = card.getBoundingClientRect();
      card.style.setProperty('--mx', (e.clientX - r.left).toFixed(0) + 'px');
      card.style.setProperty('--my', (e.clientY - r.top).toFixed(0) + 'px');
    }, { passive: true });
  }

  /* ---------- Outils KAME : chaque carte s'ouvre dans un panneau de détail ---------- */
  var sheet = document.getElementById('tool-sheet');
  if (sheet && typeof sheet.showModal === 'function') {
    var cards = all('.tool-card');
    var body = sheet.querySelector('[data-sheet-body]');
    var prevBtn = sheet.querySelector('[data-sheet-prev]');
    var nextBtn = sheet.querySelector('[data-sheet-next]');
    var current = -1, closing = false;

    function fill(i, dir) {
      var detail = cards[i].querySelector('.tc-detail');
      var clone = detail.cloneNode(true);
      body.innerHTML = '';
      body.appendChild(clone);
      var title = clone.querySelector('.td-name');
      if (title) { title.id = 'tool-sheet-title'; sheet.setAttribute('aria-labelledby', 'tool-sheet-title'); }
      prevBtn.disabled = i === 0;
      nextBtn.disabled = i === cards.length - 1;
      body.scrollTop = 0;
      if (dir && !reduced && clone.animate) {
        clone.animate([{ opacity: 0, transform: 'translateX(' + (dir * 26) + 'px)' }, { opacity: 1, transform: 'none' }],
          { duration: 420, easing: 'cubic-bezier(.22,1,.36,1)' });
      }
      current = i;
      try { history.replaceState(null, '', '#' + cards[i].id); } catch (e) {}
    }
    function openSheet(i) {
      fill(i, 0);
      if (!sheet.open) { sheet.showModal(); root.classList.add('sheet-open'); }
      var c = sheet.querySelector('.ts-close'); if (c) c.focus({ preventScroll: true });
    }
    function closeSheet() {
      if (!sheet.open || closing) return;
      if (reduced) { sheet.close(); return; }
      closing = true;
      sheet.classList.add('is-closing');
      setTimeout(function () { sheet.classList.remove('is-closing'); closing = false; sheet.close(); }, 280);
    }
    sheet.addEventListener('close', function () {
      root.classList.remove('sheet-open');
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
      var s = cards[current] && cards[current].querySelector('summary');
      if (s) s.focus({ preventScroll: true });
    });
    sheet.addEventListener('cancel', function (e) { e.preventDefault(); closeSheet(); });
    sheet.addEventListener('click', function (e) { if (e.target === sheet) closeSheet(); });
    sheet.addEventListener('keydown', function (e) {
      if (e.target.closest('a, button')) return;
      if (e.key === 'ArrowRight' && current < cards.length - 1) fill(current + 1, 1);
      if (e.key === 'ArrowLeft' && current > 0) fill(current - 1, -1);
    });
    sheet.querySelector('[data-sheet-close]').addEventListener('click', closeSheet);
    prevBtn.addEventListener('click', function () { if (current > 0) fill(current - 1, -1); });
    nextBtn.addEventListener('click', function () { if (current < cards.length - 1) fill(current + 1, 1); });
    cards.forEach(function (card, i) {
      var sum = card.querySelector('summary');
      if (sum) sum.addEventListener('click', function (e) { e.preventDefault(); openSheet(i); });
    });
    // Lien direct vers un outil (ex. outils.html#kame-agro depuis l'accueil)
    function fromHash() {
      var i = -1;
      cards.forEach(function (c, k) { if ('#' + c.id === location.hash) i = k; });
      if (i < 0) return;
      cards[i].scrollIntoView({ block: 'center' });
      setTimeout(function () { openSheet(i); }, reduced ? 0 : 350);
    }
    fromHash();
    window.addEventListener('hashchange', fromHash);
  }

  /* ---------- Onglets (Notre processus, outils de l'accueil) : la pastille glisse sous l'onglet choisi ----------
     Liste verticale sur ordinateur, rangée horizontale sur téléphone : le sens est lu dans la mise en page. */
  all('[data-tabs]').forEach(function (wrap) {
    var list = wrap.querySelector('[role="tablist"]');
    var tabs = all('[role="tab"]', wrap);
    var ink = list && list.querySelector('.tab-ink');
    function vertical() { return list && getComputedStyle(list).flexDirection === 'column'; }
    function selected() { return tabs.filter(function (t) { return t.getAttribute('aria-selected') === 'true'; })[0] || tabs[0]; }
    function moveInk(t) {
      if (!ink || !t) return;
      if (vertical()) {
        ink.style.width = ''; ink.style.height = t.offsetHeight + 'px';
        ink.style.transform = 'translateY(' + t.offsetTop + 'px)';
      } else {
        ink.style.height = ''; ink.style.width = t.offsetWidth + 'px';
        ink.style.transform = 'translateX(' + t.offsetLeft + 'px)';
      }
    }
    function select(t, focus) {
      tabs.forEach(function (x) {
        var on = x === t;
        x.setAttribute('aria-selected', String(on));
        x.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(x.getAttribute('aria-controls'));
        if (panel) panel.classList.toggle('is-active', on);
      });
      moveInk(t);
      if (focus) t.focus({ preventScroll: true });
      // Sur téléphone, l'onglet choisi est ramené dans la rangée (sans faire bouger la page)
      if (!vertical() && list.scrollWidth > list.clientWidth) {
        var left = t.offsetLeft - (list.clientWidth - t.offsetWidth) / 2;
        list.scrollTo({ left: Math.max(0, left), behavior: reduced ? 'auto' : 'smooth' });
      }
      onScroll();
    }
    tabs.forEach(function (t, i) {
      t.addEventListener('click', function () { select(t); });
      t.addEventListener('keydown', function (e) {
        var j = null;
        if (e.key === 'ArrowRight' || e.key === 'ArrowDown') j = (i + 1) % tabs.length;
        if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') j = (i - 1 + tabs.length) % tabs.length;
        if (e.key === 'Home') j = 0;
        if (e.key === 'End') j = tabs.length - 1;
        if (j !== null) { e.preventDefault(); select(tabs[j], true); }
      });
    });
    select(selected());
    window.addEventListener('resize', function () { moveInk(selected()); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { moveInk(selected()); });
  });

  /* ---------- Les animations décoratives s'arrêtent hors de l'écran (moins de calcul, défilement fluide) ---------- */
  if ('IntersectionObserver' in window) {
    var idleIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { en.target.classList.toggle('is-idle', !en.isIntersecting); });
    }, { rootMargin: '80px 0px' });
    all('.gv, .ph-deco, .cta-glow, .bee-mark, .payflow, .hero, .pill-soon').forEach(function (el) { idleIO.observe(el); });
  }
})();
