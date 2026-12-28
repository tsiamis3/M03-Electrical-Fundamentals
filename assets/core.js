// Shared code for every page of the M03 site: header + arc, language switch, question bank, quiz, local stats.
// Pages load: data/lessons.js, data/bank.js (when they need questions), then this file.

// ---- Site configuration: header links and course texts ----
const SITE = {
  TITLE: 'Electrical Fundamentals',
  KICKER: 'EASA Part-66 · Module 3',
  LINKS: [
    {label: 'Map', href: 'index.html'},
    {label: 'Home', href: 'today.html'},
    {label: 'Lessons', href: 'lessons.html'},
    {label: 'Components', href: 'components.html'},
    {label: 'Practice', href: 'practice.html'},
    {label: 'Quizzes', href: 'quizzes.html'},
    {label: 'Formulas', href: 'formulas.html'},
    {label: 'Units', href: 'units.html'},
    {label: 'Glossary', href: 'glossary.html'},
    {label: 'Simulations', href: 'sims.html'}
  ],
  STUDENT_STATUSES: ['new', 'approved'],  // statuses students see; 'fix' and 'retired' stay hidden
  PASS: 0.75
};

const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const $ = id => document.getElementById(id);
const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

// Small wrapper around localStorage that never throws (private mode, blocked storage).
class Store {
  static get(k, d) { try { const v = localStorage.getItem('m3-' + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } }
  static set(k, v) { try { localStorage.setItem('m3-' + k, JSON.stringify(v)); } catch (e) {} }
}

// Question language: 'en', 'el' or 'both' (both = English first, Greek underneath).
class Lang {
  static get() { return Store.get('lang', 'en'); }
  static set(v) { Store.set('lang', v); document.dispatchEvent(new CustomEvent('langchange')); }
  // Render a {en, el} pair as HTML in the chosen language.
  static t(o) {
    if (o == null || typeof o !== 'object') return esc(o);
    const l = Lang.get();
    if (l === 'both' && o.el && o.en && o.el !== o.en) return esc(o.en) + `<span class="alt" lang="el">${esc(o.el)}</span>`;
    return esc(l === 'el' ? (o.el || o.en) : (o.en || o.el));
  }
}

// The Tesla arc in the header: a jagged bolt between two copper electrodes, redrawn for a moment on load
// and whenever the title is clicked. With reduced motion it is drawn once and stays still.
class Arc {
  constructor(svg) { this.svg = svg; this.bolts = svg.querySelectorAll('.bolt'); this.timer = null; }
  path(x0, x1, y, amp) {
    const steps = 22, pts = [];
    for (let i = 0; i <= steps; i++) {
      const x = x0 + (x1 - x0) * i / steps;
      const env = Math.sin(Math.PI * i / steps);           // pinned at both electrodes
      pts.push(`${x.toFixed(1)},${(y + (Math.random() * 2 - 1) * amp * env).toFixed(1)}`);
    }
    return 'M' + pts.join(' L');
  }
  draw() {
    const w = this.svg.viewBox.baseVal.width;
    this.bolts.forEach((b, i) => b.setAttribute('d', this.path(34, w - 34, 32, i ? 22 : 14)));
  }
  zap(ms = 1400) {
    this.draw();
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    clearInterval(this.timer);
    const t0 = performance.now();
    this.timer = setInterval(() => { this.draw(); if (performance.now() - t0 > ms) clearInterval(this.timer); }, 70);
  }
}

class Site {
  // Build the header on every page. `sub` is the one-line description under the title.
  static header(sub) {
    const page = location.pathname.split('/').pop() || 'index.html';
    const l = Lang.get();
    const nav = SITE.LINKS.map(x => `<a href="${x.href}"${x.href === page ? ' aria-current="page"' : ''}>${esc(x.label)}</a>`).join('');
    const langs = [['en', 'EN'], ['el', 'ΕΛ'], ['both', 'EN+ΕΛ']].map(([k, t]) =>
      `<button type="button" data-lang="${k}" aria-pressed="${l === k}">${t}</button>`).join('');
    const head = document.createElement('header');
    head.className = 'lab-head';
    head.innerHTML = `<div class="wrap">
      <h1 id="title" title="Click for a spark"><small>${esc(SITE.KICKER)}</small>${esc(SITE.TITLE)}</h1>
      <svg class="arc" viewBox="0 0 1000 64" preserveAspectRatio="none" aria-hidden="true">
        <defs><radialGradient id="copperGrad" cx="35%" cy="30%"><stop offset="0" stop-color="#f3b27a"/><stop offset=".55" stop-color="#c8773d"/><stop offset="1" stop-color="#6b3a18"/></radialGradient></defs>
        <path class="bolt faint"/><path class="bolt"/>
        <circle class="electrode" cx="18" cy="32" r="16"/><circle class="electrode" cx="982" cy="32" r="16"/>
      </svg>
      ${sub ? `<p>${sub}</p>` : ''}
      <nav class="site-nav" aria-label="Site">${nav}<span class="lang" role="group" aria-label="Question language">${langs}</span></nav>
    </div>`;
    document.body.prepend(head);
    const arc = new Arc(head.querySelector('.arc'));
    arc.zap();
    head.querySelector('#title').addEventListener('click', () => arc.zap(900));
    head.querySelectorAll('.lang button').forEach(b => b.addEventListener('click', () => {
      head.querySelectorAll('.lang button').forEach(x => x.setAttribute('aria-pressed', x === b));
      Lang.set(b.dataset.lang);
    }));
  }

  static lessons() { return (window.M3_LESSONS && window.M3_LESSONS.lessons) || []; }
  static lesson(id) { return Site.lessons().find(x => x.id === id); }
  // Course units (A–F + R), in teaching order (the order of their first lesson).
  static units() {
    const u = (window.M3_LESSONS && window.M3_LESSONS.units) || {}, ls = Site.lessons();
    const first = k => { const i = ls.findIndex(l => l.unit === k); return i < 0 ? 1e9 : i; };
    return Object.keys(u).sort((a, b) => first(a) - first(b)).map(k => ({id: k, ...u[k], lessons: ls.filter(l => l.unit === k)}));
  }
  static unitName(k) { const u = ((window.M3_LESSONS || {}).units || {})[k]; return u ? (k === 'R' ? '' : `Unit ${k}: `) + u.title.en : ''; }
  static published() { return Site.lessons().filter(x => x.status === 'published'); }
  static fmtDate(iso) {
    const d = new Date(iso + 'T12:00:00');
    return d.toLocaleDateString('en-GB', {weekday: 'short', day: 'numeric', month: 'short'});
  }
  // Markdown → HTML. Uses marked (loaded from the CDN on lesson pages); falls back to plain paragraphs.
  static md(src) {
    if (window.marked) return window.marked.parse(src);
    return src.split(/\n{2,}/).map(p => `<p>${esc(p)}</p>`).join('');
  }
}

// The question bank (data/bank.js). Same question format as the M02 bank, plus `lesson` and `status`.
class Bank {
  constructor(raw) {
    this.meta = (raw && raw.meta) || {topics: {}};
    this.misc = (raw && raw.misc) || {};
    this.all = (raw && raw.questions) || [];
  }
  // Questions students may see, optionally filtered.
  pick({lessons, topics, d, statuses = SITE.STUDENT_STATUSES} = {}) {
    return this.all.filter(q => statuses.includes(q.status || 'new') &&
      (!lessons || !lessons.length || lessons.includes(q.lesson)) &&
      (!topics || !topics.length || topics.includes(q.topic)) &&
      (!d || !d.length || d.includes(q.d)));
  }
  countBy(key, list = this.pick()) { const c = {}; list.forEach(q => c[q[key]] = (c[q[key]] || 0) + 1); return c; }
  topicName(t) { return this.meta.topics[t] || {en: t, el: t}; }
}

// A list of questions on one page. mode 'practice': instant feedback per question.
// mode 'test': answer everything, then "Check answers" marks the paper. Results go to Store under `key`.
class Quiz {
  constructor(el, questions, {mode = 'practice', key = '', bank = null, onDone = null} = {}) {
    this.el = el; this.mode = mode; this.key = key; this.bank = bank; this.onDone = onDone;
    // Shuffle the options of each question once; remember where the correct one went.
    this.qs = questions.map(q => {
      const order = shuffle(q.o.map((_, i) => i));
      return {...q, order, answer: null};
    });
    this.checked = false;
    document.addEventListener('langchange', () => this.render());
  }
  letter(i) { return 'abcd'[i]; }
  render() {
    if (!this.qs.length) { this.el.innerHTML = '<p class="mute">No questions here yet.</p>'; return; }
    const show = q => this.mode === 'practice' ? q.answer !== null : this.checked;
    this.el.innerHTML = this.qs.map((q, n) => {
      const opts = q.order.map((oi, k) => {
        let cls = 'opt';
        if (show(q)) { if (oi === q.a) cls += ' ok'; else if (oi === q.answer) cls += ' bad'; }
        else if (oi === q.answer) cls += ' sel';
        return `<button class="${cls}" data-q="${n}" data-o="${oi}"${show(q) ? ' disabled' : ''}><b>${this.letter(k)}</b><span>${Lang.t(q.o[oi])}</span></button>`;
      }).join('');
      let expl = '';
      if (show(q)) {
        const tag = q.answer !== null && q.answer !== q.a && q.tags ? q.tags[q.answer] : null;
        const tip = tag && this.bank && this.bank.misc[tag] ? `<p>${Lang.t(this.bank.misc[tag])}</p>` : '';
        expl = `<div class="expl">${tip}<p>${Lang.t(q.x)}</p></div>`;
      }
      const meta = [`Q${n + 1}`, q.topic, ['', 'easy', 'medium', 'hard'][q.d] || '', q.units === '—' ? '' : q.units].filter(Boolean).join(' / ');
      return `<div class="qcard"><div class="qmeta">${esc(meta)}</div><p class="qtext">${Lang.t(q.q)}</p>${opts}${expl}</div>`;
    }).join('') + this.footer();
    this.el.querySelectorAll('.opt').forEach(b => b.addEventListener('click', () => this.choose(+b.dataset.q, +b.dataset.o)));
    const c = this.el.querySelector('[data-check]');
    if (c) c.addEventListener('click', () => this.finish());
    const r = this.el.querySelector('[data-retry]');
    if (r) r.addEventListener('click', () => { this.qs.forEach(q => { q.answer = null; q.order = shuffle(q.order); }); this.checked = false; this.render(); });
  }
  choose(n, oi) {
    const q = this.qs[n];
    if (this.mode === 'practice' ? q.answer !== null : this.checked) return;
    q.answer = oi;
    this.render();
    if (this.mode === 'practice' && this.qs.every(x => x.answer !== null)) this.finish();
  }
  footer() {
    const done = this.qs.filter(q => q.answer !== null).length, ok = this.qs.filter(q => q.answer === q.a).length;
    if (this.mode === 'test' && !this.checked)
      return `<div class="row" style="margin-top:12px"><span class="mute">${done} of ${this.qs.length} answered</span><span class="spacer"></span><button class="btn" data-check>Check answers</button></div>`;
    const finished = this.mode === 'test' ? this.checked : done === this.qs.length;
    const pct = Math.round(100 * ok / this.qs.length);
    return `<div class="row" style="margin-top:14px"><span class="score ${finished ? (ok / this.qs.length >= SITE.PASS ? 'pass' : 'fail') : ''}">${ok}/${this.qs.length}</span>` +
      `<span class="mute">${finished ? pct + '% correct' : done + ' answered'}</span><span class="spacer"></span>` +
      (finished ? '<button class="btn alt" data-retry>Try again</button>' : '') + '</div>';
  }
  finish() {
    this.checked = true;
    const ok = this.qs.filter(q => q.answer === q.a).length;
    if (this.key) {
      const best = Store.get('best', {});
      const prev = best[this.key];
      if (!prev || ok / this.qs.length > prev.ok / prev.n) best[this.key] = {ok, n: this.qs.length, at: Date.now()};
      Store.set('best', best);
    }
    this.render();
    if (this.onDone) this.onDone(ok, this.qs.length);
  }
}

// ---- Acronyms (data/glossary.js) ----
// Glossary.link(el) turns every acronym inside el into a link to glossary.html#KEY.
// Hover (mouse), keyboard focus or a long press (touch) opens a small pop-up with what it stands for
// and a link to the glossary entry. A short tap or a click goes straight to the glossary.
// Catalogue of components (data/components.js): shared by components.html, component.html and the lesson pages.
class Components {
  static data() { return window.M3_COMPONENTS || {groups: [], items: []}; }
  static get(id) { return this.data().items.find(c => c.id === id); }
  static inLesson(id) { return this.data().items.filter(c => c.lessons.includes(id)); }
  static href(c) { return `component.html?id=${encodeURIComponent(c.id)}`; }
  static commons(m) { return `https://commons.wikimedia.org/wiki/File:${encodeURIComponent(m.file.replace(/ /g, '_'))}`; }
  // Photos come straight from the thumbnail server of Wikimedia Commons; figures of the notes are local files.
  // urls() = the addresses to try, in order: the size we want, smaller ones (small originals have no big thumbnail), the original.
  static urls(m, width) {
    if (m.img) return [m.img];
    const f = encodeURIComponent(m.file.replace(/ /g, '_')), base = 'https://upload.wikimedia.org/wikipedia/commons/';
    const sizes = [960, 500, 330].filter(w => w <= width);
    return [...sizes.map(w => `${base}thumb/${m.dir}/${f}/${w}px-${f}`), `${base}${m.dir}/${f}`];
  }
  static img(m, alt, width) {
    const u = this.urls(m, width);
    return `<img src="${esc(u[0])}" data-next="${esc(u.slice(1).join(' '))}" alt="${esc(alt)}" loading="lazy" onerror="Components.retry(this)">`;
  }
  // A photo failed: wait a moment, then try the next address. When none is left, show the placeholder.
  static retry(img) {
    const next = (img.dataset.next || '').split(' ').filter(Boolean);
    if (!next.length) { img.closest('.pic').classList.add('nopic'); img.remove(); return; }
    img.dataset.next = next.slice(1).join(' ');
    setTimeout(() => { img.src = next[0]; }, 400 + Math.random() * 800);
  }
  // ---- Links in the text: the first mention of a component in every section of a page ----
  // Words come from the "words:" lines of data/components/*.md. "-" and space are the same, * = any ending.
  static rule(word) {
    const p = word.replace(/[.+?^${}()|[\]\\/]/g, '\\$&').replace(/[-–\s]/g, '[-–\\s]').replace(/\*/g, '\\p{L}*');
    return word.endsWith('*') ? p : p + 's?';
  }
  static rules(page) {
    const all = [...this.data().items, ...this.data().groups.filter(g => g.words)], out = [];
    for (const x of all) for (const w of x.words || []) {
      const only = w.match(/^(L\d\d)=(.+)$/);
      if (only && only[1] !== page) continue;
      const word = only ? only[2] : w;
      const exact = only ? word.replace(/[.*+?^${}()|[\]\\/]/g, '\\$&') : null;
      out.push({x, word, src: exact || this.rule(word), test: new RegExp(`^(?:${exact || this.rule(word)})$`, only ? 'u' : 'iu')});
    }
    return out.sort((a, b) => b.word.length - a.word.length);
  }
  // An old browser that cannot run the search just shows the page without these links.
  static link(root, page) { try { this.addLinks(root, page); } catch (e) { console.warn('component links:', e); } }
  static addLinks(root, page) {
    const rules = this.rules(page);
    if (!root || !rules.length) return;
    const rx = new RegExp(`(?<![\\p{L}\\p{N}])(?:${rules.map(r => r.src).join('|')})(?![\\p{L}\\p{N}])`, 'giu');
    // Sections start at every h2. Inside a section the headings come last: prefer the link in the text.
    const sections = [{text: [], head: []}];
    const walk = document.createTreeWalker(root, NodeFilter.SHOW_ELEMENT | NodeFilter.SHOW_TEXT, {
      acceptNode: n => n.nodeType === 1 ? (n.matches(Glossary.SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT) : NodeFilter.FILTER_ACCEPT
    });
    while (walk.nextNode()) {
      const n = walk.currentNode;
      if (n.nodeType === 1) { if (n.tagName === 'H2') sections.push({text: [], head: []}); continue; }
      sections[sections.length - 1][n.parentElement.closest('h2, h3') ? 'head' : 'text'].push(n);
    }
    for (const s of sections) {
      const done = new Set();
      for (const node of [...s.text, ...s.head]) {
        const t = node.nodeValue, frag = document.createDocumentFragment();
        let last = 0;
        for (const m of t.matchAll(rx)) {
          const r = rules.find(q => q.test.test(m[0]));
          if (!r || done.has(r.x.id)) continue;
          done.add(r.x.id);
          const a = document.createElement('a');
          a.className = 'abbr comp-ref';
          a.href = r.x.title ? `components.html#${r.x.id}` : this.href(r.x);
          a.dataset.comp = r.x.id;
          a.textContent = m[0];
          frag.append(t.slice(last, m.index), a);
          last = m.index + m[0].length;
        }
        if (last) { frag.append(t.slice(last)); node.replaceWith(frag); }
      }
    }
    Glossary.listen(root);
  }
  // Content of the pop-up of a link.
  static tipHTML(id) {
    const c = this.get(id), g = !c && this.data().groups.find(x => x.id === id);
    if (g) return `<b>${Lang.t(g.title)}</b><span class="el">${Lang.t(g.intro)}</span><a href="components.html#${g.id}">${Lang.t({en: 'See all the types →', el: 'Δες όλα τα είδη →'})}</a>`;
    if (!c) return '';
    return `<span class="pic">${this.img(c.media[0], '', 330)}</span><b>${Lang.t(c.name)}</b><span class="el">${Lang.t(c.what)}</span>` +
      `<a href="${this.href(c)}">${Lang.t({en: 'More about it →', el: 'Περισσότερα →'})}</a>`;
  }
  static card(c) {
    return `<a class="comp-card" href="${this.href(c)}"><span class="pic">${this.img(c.media[0], '', 330)}</span>
      <span class="txt"><b>${Lang.t(c.name)}</b><span class="mute small">${Lang.t(c.what)}</span></span></a>`;
  }
}

class Glossary {
  static SKIP = 'a, code, pre, h1, .formula, .katex, .katex-display, script, style, button, svg, .sim-box';
  static LONG_PRESS_MS = 450;

  static terms() { return (window.M3_GLOSSARY && window.M3_GLOSSARY.terms) || []; }
  // word as written in the notes -> glossary entry (keys and aliases)
  static index() {
    if (!this._index) {
      this._index = new Map();
      for (const t of this.terms()) [t.key, ...(t.alias || [])].forEach(w => this._index.set(w, t));
    }
    return this._index;
  }
  static regex() {
    const words = [...this.index().keys()].sort((a, b) => b.length - a.length)
      .map(w => w.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'));
    // group 1: what comes before (start or a non-letter), group 2: the acronym. Must not touch letters or digits after.
    return new RegExp(`(^|[^A-Za-z0-9])(${words.join('|')})(?![A-Za-z0-9])`, 'g');
  }
  static href(t) { return `glossary.html#${encodeURIComponent(t.key)}`; }

  static link(root) {
    if (!root || !this.terms().length) return;
    const rx = this.regex(), nodes = [];
    const walk = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: n => n.parentElement.closest(this.SKIP) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT
    });
    while (walk.nextNode()) nodes.push(walk.currentNode);
    for (const node of nodes) {
      const s = node.nodeValue;
      rx.lastIndex = 0;
      if (!rx.test(s)) continue;
      rx.lastIndex = 0;
      const frag = document.createDocumentFragment();
      let last = 0, m;
      while ((m = rx.exec(s))) {
        const start = m.index + m[1].length, t = this.index().get(m[2]);
        frag.append(s.slice(last, start));
        const a = document.createElement('a');
        a.className = 'abbr';
        a.href = this.href(t);
        a.dataset.key = t.key;
        a.textContent = m[2];
        a.setAttribute('aria-label', `${m[2]}: ${t.full}`);
        frag.append(a);
        last = start + m[2].length;
      }
      frag.append(s.slice(last));
      node.replaceWith(frag);
    }
    this.listen(root);
  }

  // One pop-up for the whole page.
  static tip() {
    if (!this._tip) {
      const d = document.createElement('div');
      d.className = 'abbr-tip';
      d.setAttribute('role', 'tooltip');
      d.id = 'abbr-tip';
      d.hidden = true;
      d.addEventListener('mouseenter', () => clearTimeout(this._hideTimer));
      d.addEventListener('mouseleave', () => this.hideSoon());
      document.body.append(d);
      document.addEventListener('keydown', e => { if (e.key === 'Escape') this.hide(); });
      document.addEventListener('pointerdown', e => {
        if (!e.target.closest('.abbr, .abbr-tip')) this.hide();
      });
      window.addEventListener('scroll', () => { if (this._touch) this.hide(); }, {passive: true});
      this._tip = d;
    }
    return this._tip;
  }
  static show(a) {
    const comp = a.dataset.comp;
    const t = comp ? null : this.index().get(a.textContent) || this.terms().find(x => x.key === a.dataset.key);
    if (!t && !comp) return;
    const same = t && Components.data().items.find(c => c.abbr === t.key);   // an acronym that is also a component
    clearTimeout(this._hideTimer);
    const d = this.tip();
    d.innerHTML = comp ? Components.tipHTML(comp) : `<b>${esc(t.key)}</b> ${esc(t.full)}<span class="el">${esc(t.el)}</span>` +
      `<a href="${this.href(t)}">More in the glossary →</a>` + (same ? `<br><a href="${Components.href(same)}">See the component →</a>` : '');
    d.hidden = false;
    a.setAttribute('aria-describedby', 'abbr-tip');
    // Above the word if there is room, else below; kept inside the screen.
    const r = a.getBoundingClientRect(), w = d.offsetWidth, h = d.offsetHeight, pad = 8;
    let left = Math.min(Math.max(pad, r.left + r.width / 2 - w / 2), innerWidth - w - pad);
    let top = r.top - h - 8 >= pad ? r.top - h - 8 : r.bottom + 8;
    d.style.left = `${left + scrollX}px`;
    d.style.top = `${top + scrollY}px`;
  }
  static hide() { clearTimeout(this._hideTimer); if (this._tip) this._tip.hidden = true; }
  static hideSoon() { clearTimeout(this._hideTimer); this._hideTimer = setTimeout(() => this.hide(), 250); }

  static listen(root) {
    if (root._abbrListening) return;
    root._abbrListening = true;
    const target = e => e.target.closest && e.target.closest('.abbr');
    let timer = null, start = null, pressed = null;
    // Mouse: hover.
    root.addEventListener('pointerover', e => { const a = target(e); if (a && e.pointerType === 'mouse') { this._touch = false; this.show(a); } });
    root.addEventListener('pointerout', e => { if (target(e) && e.pointerType === 'mouse') this.hideSoon(); });
    // Keyboard: focus.
    root.addEventListener('focusin', e => { const a = target(e); if (a) this.show(a); });
    root.addEventListener('focusout', e => { if (target(e)) this.hideSoon(); });
    // Touch: long press opens the pop-up; a short tap follows the link.
    root.addEventListener('pointerdown', e => {
      const a = target(e);
      this._touch = e.pointerType !== 'mouse';
      if (!a || !this._touch) return;
      start = {x: e.clientX, y: e.clientY};
      pressed = null;
      clearTimeout(timer);
      timer = setTimeout(() => { pressed = a; this.show(a); }, this.LONG_PRESS_MS);
    });
    const cancel = () => clearTimeout(timer);
    root.addEventListener('pointerup', cancel);
    root.addEventListener('pointercancel', cancel);
    root.addEventListener('pointermove', e => {
      if (start && Math.hypot(e.clientX - start.x, e.clientY - start.y) > 10) cancel();
    });
    root.addEventListener('click', e => {
      const a = target(e);
      if (a && pressed === a) { e.preventDefault(); pressed = null; }   // the long press already opened the pop-up
    });
    root.addEventListener('contextmenu', e => { if (target(e)) e.preventDefault(); });
  }
}
