// Interactive figures for the "going deeper" pages. A page asks for one with
//   <div class="sim" data-sim="skin"></div>      (skin | paschen | antenna | leadacid)
// and deep.html calls Sims.mount(container) after the Markdown is rendered.
// Everything is drawn on a <canvas>; no libraries.

const MU0 = 4e-7 * Math.PI;
// Text in the site's language (EN, ΕΛ; EN+ΕΛ shows English). Lang comes from core.js.
const L = (el, en) => (typeof Lang !== 'undefined' && Lang.get() === 'el') ? el : en;

// A small 2-D plot: linear or log axes, grid, curves, markers. Redraws to the width of its box.
class Plot {
  constructor(canvas, {x, y, xlog = false, ylog = false, xlabel = '', ylabel = ''}) {
    this.c = canvas; this.ctx = canvas.getContext('2d');
    Object.assign(this, {x, y, xlog, ylog, xlabel, ylabel});
    this.ink = '#22201b'; this.grid = 'rgba(34,32,27,.15)';
    this.pad = {l: 58, r: 24, t: 12, b: 42};
  }
  size() {
    const w = this.c.parentElement.clientWidth, h = Math.max(220, Math.min(320, w * 0.62)), r = window.devicePixelRatio || 1;
    this.c.width = w * r; this.c.height = h * r; this.c.style.width = w + 'px'; this.c.style.height = h + 'px';
    this.ctx.setTransform(r, 0, 0, r, 0, 0); this.w = w; this.h = h;
  }
  tx(v) { const [a, b] = this.x, f = this.xlog ? (Math.log10(v) - Math.log10(a)) / (Math.log10(b) - Math.log10(a)) : (v - a) / (b - a);
    return this.pad.l + f * (this.w - this.pad.l - this.pad.r); }
  ty(v) { const [a, b] = this.y, f = this.ylog ? (Math.log10(v) - Math.log10(a)) / (Math.log10(b) - Math.log10(a)) : (v - a) / (b - a);
    return this.h - this.pad.b - f * (this.h - this.pad.t - this.pad.b); }
  ticks(range, log) {
    const [a, b] = range;
    if (log) { const out = []; for (let e = Math.ceil(Math.log10(a)); e <= Math.floor(Math.log10(b)); e++) out.push(10 ** e); return out; }
    const step = 10 ** Math.floor(Math.log10((b - a) / 4)), n = (b - a) / step, s = n > 8 ? step * 2 : step, out = [];
    for (let v = Math.ceil(a / s) * s; v <= b + 1e-12; v += s) out.push(+v.toPrecision(10));
    return out;
  }
  fmt(v, log) {
    if (!log) return String(+v.toPrecision(4));
    const e = Math.round(Math.log10(v)), sup = '⁰¹²³⁴⁵⁶⁷⁸⁹';
    if (e >= 0 && e <= 2) return String(v);
    return '10' + (e < 0 ? '⁻' : '') + String(Math.abs(e)).split('').map(d => sup[+d]).join('');
  }
  axes() {
    const g = this.ctx; g.clearRect(0, 0, this.w, this.h);
    g.font = '12px system-ui, sans-serif'; g.fillStyle = this.ink; g.strokeStyle = this.grid; g.lineWidth = 1;
    for (const v of this.ticks(this.x, this.xlog)) { const X = this.tx(v); g.beginPath(); g.moveTo(X, this.pad.t); g.lineTo(X, this.h - this.pad.b); g.stroke();
      g.textAlign = 'center'; g.fillText(this.fmt(v, this.xlog), X, this.h - this.pad.b + 15); }
    for (const v of this.ticks(this.y, this.ylog)) { const Y = this.ty(v); g.beginPath(); g.moveTo(this.pad.l, Y); g.lineTo(this.w - this.pad.r, Y); g.stroke();
      g.textAlign = 'right'; g.fillText(this.fmt(v, this.ylog), this.pad.l - 5, Y + 4); }
    g.strokeStyle = this.ink; g.beginPath(); g.moveTo(this.pad.l, this.pad.t); g.lineTo(this.pad.l, this.h - this.pad.b); g.lineTo(this.w - this.pad.r, this.h - this.pad.b); g.stroke();
    g.textAlign = 'center'; g.fillText(this.xlabel, (this.pad.l + this.w - this.pad.r) / 2, this.h - 6);
    g.save(); g.translate(13, (this.pad.t + this.h - this.pad.b) / 2); g.rotate(-Math.PI / 2); g.fillText(this.ylabel, 0, 0); g.restore();
  }
  curve(xs, ys, color, width = 2.2) {
    const g = this.ctx; g.strokeStyle = color; g.lineWidth = width; g.beginPath(); let on = false;
    xs.forEach((x, i) => { const y = ys[i]; if (!isFinite(y) || y < this.y[0] || y > this.y[1]) { on = false; return; }
      const X = this.tx(x), Y = this.ty(y); on ? g.lineTo(X, Y) : g.moveTo(X, Y); on = true; });
    g.stroke();
  }
  dot(x, y, color, label) {
    const g = this.ctx, X = this.tx(x), Y = this.ty(y);
    g.fillStyle = color; g.beginPath(); g.arc(X, Y, 5, 0, 2 * Math.PI); g.fill();
    if (label) { g.font = '600 12px system-ui, sans-serif'; g.textAlign = X > this.w * 0.6 ? 'right' : 'left'; g.fillText(label, X + (X > this.w * 0.6 ? -9 : 9), Y - 8); }
  }
  vline(x, color) { const g = this.ctx, X = this.tx(x); g.strokeStyle = color; g.setLineDash([4, 4]); g.lineWidth = 1.2;
    g.beginPath(); g.moveTo(X, this.pad.t); g.lineTo(X, this.h - this.pad.b); g.stroke(); g.setLineDash([]); }
}

const logspace = (a, b, n) => Array.from({length: n}, (_, i) => 10 ** (Math.log10(a) + (Math.log10(b) - Math.log10(a)) * i / (n - 1)));
const linspace = (a, b, n) => Array.from({length: n}, (_, i) => a + (b - a) * i / (n - 1));
const num = (v, d = 3) => Number(v).toLocaleString(L('el-GR', 'en-GB'), {maximumSignificantDigits: d});

// Base class: builds the box (controls + canvas + readout) and redraws on input and on resize.
class Sim {
  constructor(el) {
    this.el = el; el.classList.add('sim-box');
    el.innerHTML = `<div class="sim-controls">${this.controls()}</div><canvas></canvas><p class="sim-out"></p>`;
    this.canvas = el.querySelector('canvas'); this.out = el.querySelector('.sim-out');
    el.querySelectorAll('input, select').forEach(i => i.addEventListener('input', () => this.draw()));
    window.addEventListener('resize', () => this.draw());
    this.draw();
  }
  val(name) { const i = this.el.querySelector(`[name="${name}"]`); return i.type === 'range' ? +i.value : i.value; }
  slider(name, label, min, max, step, value) {
    return `<label>${label} <span data-show="${name}"></span><input type="range" name="${name}" min="${min}" max="${max}" step="${step}" value="${value}"></label>`;
  }
  show(name, text) { this.el.querySelector(`[data-show="${name}"]`).textContent = text; }
}

// Skin depth: choose the material and the frequency; see δ and the current profile.
class SkinSim extends Sim {
  static MATERIALS = {cu: [['Χαλκός', 'Copper'], 1.68e-8, 1], al: [['Αλουμίνιο', 'Aluminium'], 2.65e-8, 1], ss: [['Ανοξείδωτος χάλυβας', 'Stainless steel'], 7.2e-7, 1], fe: [['Μαλακός χάλυβας (μr≈100)', 'Mild steel (μr≈100)'], 1.6e-7, 100]};
  controls() {
    return `<label>${L('Υλικό', 'Material')} <select name="mat">${Object.entries(SkinSim.MATERIALS).map(([k, m]) => `<option value="${k}"${k === 'al' ? ' selected' : ''}>${L(...m[0])}</option>`).join('')}</select></label>` +
      this.slider('logf', L('Συχνότητα', 'Frequency'), 1, 7, 0.001, Math.log10(400));
  }
  draw() {
    const [, rho, mur] = SkinSim.MATERIALS[this.val('mat')], f = 10 ** this.val('logf');
    const d = Math.sqrt(2 * rho / (2 * Math.PI * f * MU0 * mur)) * 1e3;           // mm
    this.show('logf', f >= 1e6 ? num(f / 1e6) + ' MHz' : f >= 1e3 ? num(f / 1e3) + ' kHz' : num(f) + ' Hz');
    const xmax = Math.min(Math.max(5 * d, 0.05), 20);
    const p = new Plot(this.canvas, {x: [0, xmax], y: [0, 1.05], xlabel: L('βάθος από την επιφάνεια (mm)', 'depth below the surface (mm)'), ylabel: L('|J| / |J επιφάνειας|', '|J| / |J at surface|')});
    p.size(); p.axes();
    const xs = linspace(0, xmax, 200);
    p.curve(xs, xs.map(x => Math.exp(-x / d)), '#b8622b');
    p.dot(d, Math.exp(-1), '#b23a2a', `δ = ${num(d)} mm (37 %)`);
    this.out.innerHTML = L(`Βάθος διείσδυσης <b>δ = ${num(d)} mm</b>. Στα 3δ = ${num(3 * d)} mm έχει μείνει μόνο το 5 % της επιφανειακής πυκνότητας ρεύματος.`,
      `Skin depth <b>δ = ${num(d)} mm</b>. At 3δ = ${num(3 * d)} mm only 5 % of the surface current density is left.`) +
      (d < 1 ? L(' Ένας έλεγχος δινορρευμάτων σε αυτή τη συχνότητα «βλέπει» μόνο την επιφάνεια.', ' An eddy-current inspection at this frequency "sees" only the surface.') : '');
  }
}

// Paschen: choose altitude and gap; see where the point sits on the breakdown curve.
class PaschenSim extends Sim {
  static A = 15; static B = 365; static G = 0.01;
  static vb(pd) { const k = Math.log(Math.log(1 + 1 / PaschenSim.G)); return PaschenSim.B * pd / (Math.log(PaschenSim.A * pd) - k); }
  static isa(h) { return h <= 11000 ? 1013.25 * (1 - 2.25577e-5 * h) ** 5.25588 : 226.32 * Math.exp(-(h - 11000) / 6341.6); }
  controls() { return this.slider('h', L('Ύψος', 'Altitude'), 0, 20000, 100, 12000) + this.slider('gap', L('Διάκενο', 'Gap'), -1, 1, 0.01, 0); }
  draw() {
    const h = this.val('h'), gap = 10 ** this.val('gap');                         // gap in mm
    this.show('h', num(h / 1000, 3) + ' km'); this.show('gap', num(gap, 2) + ' mm');
    const p_hpa = PaschenSim.isa(h), pd = p_hpa * 0.750062 * gap / 10, V = PaschenSim.vb(pd);
    const k = Math.log(Math.log(1 + 1 / PaschenSim.G)), pdmin = Math.exp(k) / PaschenSim.A * 1.05;
    const plot = new Plot(this.canvas, {x: [0.3, 1000], y: [100, 1e5], xlog: true, ylog: true, xlabel: 'p · d (Torr · cm)', ylabel: L('τάση διάσπασης (V)', 'breakdown voltage (V)')});
    plot.size(); plot.axes();
    const xs = logspace(pdmin, 1000, 300); plot.curve(xs, xs.map(PaschenSim.vb), '#b8622b');
    const g = plot.ctx; g.strokeStyle = '#8a8577'; g.setLineDash([4, 4]); g.beginPath(); g.moveTo(plot.tx(0.3), plot.ty(540)); g.lineTo(plot.tx(1000), plot.ty(540)); g.stroke(); g.setLineDash([]);
    if (pd > pdmin) plot.dot(pd, V, '#1d5f86', num(V, 3) + ' V');
    this.out.innerHTML = L(`Πίεση <b>${num(p_hpa, 3)} hPa</b>, p·d = ${num(pd, 3)} Torr·cm, τάση διάσπασης ≈ <b>${pd > pdmin ? num(V, 3) + ' V' : '—'}</b>.`,
        `Pressure <b>${num(p_hpa, 3)} hPa</b>, p·d = ${num(pd, 3)} Torr·cm, breakdown voltage ≈ <b>${pd > pdmin ? num(V, 3) + ' V' : '—'}</b>.`) +
      (pd > pdmin && V < 540 ? L(' <b>Κάτω από τα 540 V</b> ενός δικτύου ±270 V DC: κίνδυνος τόξου.', ' <b>Below the 540 V</b> of a ±270 V DC network: risk of arcing.') : '') +
      L(' Η διακεκομμένη γραμμή είναι τα 540 V.', ' The dashed line is 540 V.');
  }
}

// Dipole antenna: choose the length in wavelengths and the frequency; see the power pattern.
class AntennaSim extends Sim {
  controls() { return this.slider('L', L('Μήκος L / λ', 'Length L / λ'), 0.05, 2, 0.01, 0.5) + this.slider('f', L('Συχνότητα', 'Frequency'), 30, 1100, 1, 125); }
  pattern(th, L) { const kl2 = Math.PI * L, s = Math.sin(th); if (Math.abs(s) < 1e-6) return 0;
    return ((Math.cos(kl2 * Math.cos(th)) - Math.cos(kl2)) / s) ** 2; }
  draw() {
    const Lw = this.val('L'), f = this.val('f') * 1e6, lam = 299792458 / f;
    this.show('L', num(Lw, 2)); this.show('f', num(f / 1e6, 4) + ' MHz');
    const c = this.canvas, w = c.parentElement.clientWidth, h = Math.min(320, w * 0.75), r = window.devicePixelRatio || 1;
    c.width = w * r; c.height = h * r; c.style.width = w + 'px'; c.style.height = h + 'px';
    const g = c.getContext('2d'); g.setTransform(r, 0, 0, r, 0, 0); g.clearRect(0, 0, w, h);
    const cx = w / 2, cy = h / 2, R = h * 0.44, ths = linspace(0, 2 * Math.PI, 721), vals = ths.map(t => this.pattern(t, Lw)), mx = Math.max(...vals);
    g.strokeStyle = 'rgba(34,32,27,.18)'; g.lineWidth = 1;
    for (const q of [0.5, 1]) { g.beginPath(); g.arc(cx, cy, R * q, 0, 2 * Math.PI); g.stroke(); }
    g.beginPath(); g.moveTo(cx - R, cy); g.lineTo(cx + R, cy); g.moveTo(cx, cy - R); g.lineTo(cx, cy + R); g.stroke();
    g.strokeStyle = '#1d5f86'; g.lineWidth = 2.2; g.beginPath();
    ths.forEach((t, i) => { const rr = R * vals[i] / mx, X = cx + rr * Math.sin(t), Y = cy - rr * Math.cos(t); i ? g.lineTo(X, Y) : g.moveTo(X, Y); });
    g.stroke();
    g.strokeStyle = '#22201b'; g.lineWidth = 4; g.beginPath(); g.moveTo(cx, cy - R * 0.25); g.lineTo(cx, cy + R * 0.25); g.stroke();
    g.fillStyle = '#22201b'; g.font = '12px system-ui, sans-serif'; g.textAlign = 'left';
    g.fillText(L('κεραία (κατακόρυφη)', 'antenna (vertical)'), cx + 8, cy - R * 0.25);
    this.out.innerHTML = L(`Στα ${num(f / 1e6, 4)} MHz: λ = <b>${num(lam, 3)} m</b>, η κεραία έχει μήκος <b>${num(Lw * lam, 3)} m</b>. Μονόπολο λ/4 πάνω στην άτρακτο: <b>${num(lam / 4 * 100, 3)} cm</b>.`,
        `At ${num(f / 1e6, 4)} MHz: λ = <b>${num(lam, 3)} m</b>, the antenna is <b>${num(Lw * lam, 3)} m</b> long. A λ/4 monopole on the fuselage: <b>${num(lam / 4 * 100, 3)} cm</b>.`) +
      (Lw > 1.05 ? L(' Πάνω από 1 λ το διάγραμμα σπάει σε λοβούς: η κεραία στέλνει σε «λάθος» γωνίες.', ' Above 1 λ the pattern breaks into lobes: the antenna sends power at the "wrong" angles.') : '');
  }
}

// Lead-acid cell, step by step: molecules split into ions, electrons go round the wire, ions recombine.
// One "unit" of reaction: one Pb on the − plate, one PbO₂ on the +, two H₂SO₄. Buttons: discharge / charge, back / next / play.
class LeadAcidSim {
  static COL = {Pb: ['#b9bdc3', '#4a4e54'], O: ['#f0a58f', '#993c1d'], H: ['#b5df95', '#3b6d11'], S: ['#f6d27a', '#854f0b'], e: ['#c9c0f6', '#3c3489']};
  static PARTS = {Pbn: ['Pb', 16], Pbp: ['Pb', 16], O1: ['O', 13], O2: ['O', 13], S1: ['S', 18], S2: ['S', 18],
    H1: ['H', 10], H2: ['H', 10], H3: ['H', 10], H4: ['H', 10], e1: ['e', 9], e2: ['e', 9]};
  static CAPS = ['capN', 'capP', 'capA', 'capB', 'capW1', 'capW2'];
  static START = {Pbn: [62, 215, 'Pb', 1], Pbp: [298, 215, 'Pb', 1], O1: [298, 186, 'O', 1], O2: [298, 244, 'O', 1],
    S1: [160, 160, 'SO₄', 1], H1: [140, 140, 'H', 1], H2: [180, 140, 'H', 1], S2: [190, 265, 'SO₄', 1], H3: [170, 245, 'H', 1], H4: [210, 245, 'H', 1],
    e1: [31, 110, 'e⁻', 0], e2: [31, 110, 'e⁻', 0], capN: [62, 250, 'Pb', 1], capP: [298, 280, 'PbO₂', 1], capA: [160, 188, 'H₂SO₄', 1],
    capB: [190, 293, 'H₂SO₄', 1], capW1: [250, 180, 'H₂O', 0], capW2: [250, 292, 'H₂O', 0]};
  // Each step: [changes, title, equation, text, specific gravity note]. Text pairs are [Greek, English].
  static DIS = [
    [{}, ['Φορτισμένο στοιχείο', 'Charged cell'], 'Pb | H₂SO₄ | PbO₂',
      ['Στο − μεταλλικός μόλυβδος (Pb), στο + διοξείδιο του μολύβδου (PbO₂), ανάμεσα θειικό οξύ σε νερό.', 'Metallic lead (Pb) on the −, lead dioxide (PbO₂) on the +, sulphuric acid in water between them.'],
      ['SG ≈ 1,28: πυκνό οξύ', 'SG ≈ 1.28: strong acid']],
    [{S1: [150, 178, 'SO₄²⁻'], H1: [120, 130, 'H⁺'], H2: [205, 135, 'H⁺'], S2: [170, 268, 'SO₄²⁻'], H3: [235, 195, 'H⁺'], H4: [125, 238, 'H⁺'], capA: [, , , 0], capB: [, , , 0]},
      ['1. Το οξύ διίσταται σε ιόντα', '1. The acid splits into ions'], 'H₂SO₄ → 2H⁺ + SO₄²⁻',
      ['Μέσα στο νερό κάθε μόριο δίνει δύο H⁺ και ένα SO₄²⁻. Αυτά τα ιόντα κινούνται ελεύθερα και μεταφέρουν το ρεύμα μέσα στο στοιχείο.', 'In water each molecule gives two H⁺ and one SO₄²⁻. These ions move freely and carry the current inside the cell.']],
    [{Pbn: [, , 'Pb²⁺'], capN: [, , , 0], e1: [31, 98, , 1], e2: [31, 74, , 1]},
      ['2. Οξείδωση στο − (άνοδος)', '2. Oxidation at the − (anode)'], 'Pb → Pb²⁺ + 2e⁻',
      ['Κάθε άτομο μολύβδου της αρνητικής πλάκας χάνει 2 ηλεκτρόνια, που φεύγουν στο σύρμα. Το Pb²⁺ μένει πάνω στην πλάκα.', 'Each lead atom of the negative plate loses 2 electrons, which leave into the wire. The Pb²⁺ stays on the plate.']],
    [{e1: [329, 74], e2: [329, 98]},
      ['3. Τα ηλεκτρόνια περνούν από το φορτίο', '3. The electrons pass through the load'], 'e⁻: − → φορτίο → +',
      ['Τα 2 e⁻ πάνε από το − στο + μέσα από τη λάμπα: αυτό είναι το ρεύμα που χρησιμοποιούμε. Από τον ηλεκτρολύτη ηλεκτρόνια δεν περνούν.', 'The 2 e⁻ go from − to + through the lamp: this is the current we use. No electrons cross the electrolyte.']],
    [{e1: [298, 215, , 0], e2: [298, 215, , 0], Pbp: [, , 'Pb²⁺'], O1: [255, 150, 'O²⁻'], O2: [255, 262, 'O²⁻'], capP: [, , , 0], H1: [222, 118], H2: [285, 128], H3: [220, 300], H4: [290, 300]},
      ['4. Αναγωγή στο + (κάθοδος)', '4. Reduction at the + (cathode)'], 'PbO₂ + 2e⁻ → Pb²⁺ + 2O²⁻',
      ['Στο PbO₂ ο μόλυβδος είναι Pb⁴⁺. Παίρνει τα 2 e⁻ και γίνεται Pb²⁺. Τα δύο οξυγόνα φεύγουν ως O²⁻ και τα H⁺ πλησιάζουν.', 'In PbO₂ the lead is Pb⁴⁺. It takes the 2 e⁻ and becomes Pb²⁺. The two oxygens leave as O²⁻ and the H⁺ come close.']],
    [{O1: [250, 150, 'O'], H1: [232, 134, 'H'], H2: [268, 134, 'H'], O2: [250, 262, 'O'], H3: [232, 246, 'H'], H4: [268, 246, 'H'], capW1: [, , , 1], capW2: [, , , 1]},
      ['5. Σχηματίζεται νερό', '5. Water forms'], 'O²⁻ + 2H⁺ → H₂O',
      ['Κάθε O²⁻ ενώνεται με δύο H⁺ του οξέος και δίνει νερό. Το οξύ καταναλώνεται.', 'Each O²⁻ joins two H⁺ from the acid to make water. The acid is used up.']],
    [{S1: [62, 180, 'SO₄'], Pbn: [, , 'Pb'], capN: [62, 250, 'PbSO₄', 1], S2: [298, 180, 'SO₄'], Pbp: [, , 'Pb'], capP: [298, 250, 'PbSO₄', 1]},
      ['6. PbSO₄ και στις δύο πλάκες', '6. PbSO₄ on both plates'], 'Pb²⁺ + SO₄²⁻ → PbSO₄',
      ['Τα SO₄²⁻ ενώνονται με τα Pb²⁺ και των δύο πλακών. Το PbSO₄ δεν διαλύεται, μένει πάνω στην πλάκα. Το οξύ «μπήκε» στις πλάκες και έμεινε νερό.', 'The SO₄²⁻ join the Pb²⁺ of both plates. PbSO₄ does not dissolve, so it stays on the plate. The acid has gone into the plates and water is left.'],
      ['SG ≈ 1,15: αραιό. Συνολικά: Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O', 'SG ≈ 1.15: weak. Overall: Pb + PbO₂ + 2H₂SO₄ → 2PbSO₄ + 2H₂O']]
  ];
  static CHG = [
    [{}, ['Αποφορτισμένο στοιχείο', 'Discharged cell'], 'PbSO₄ | H₂O | PbSO₄',
      ['Και οι δύο πλάκες είναι PbSO₄ και ο ηλεκτρολύτης σχεδόν νερό. Συνδέουμε φορτιστή με μεγαλύτερη τάση, + με + και − με −.', 'Both plates are PbSO₄ and the electrolyte is almost water. Connect a charger with a higher voltage, + to + and − to −.'],
      ['SG ≈ 1,15', 'SG ≈ 1.15']],
    [{S1: [130, 178, 'SO₄²⁻'], S2: [195, 205, 'SO₄²⁻'], Pbn: [, , 'Pb²⁺'], Pbp: [, , 'Pb²⁺'], capN: [, , , 0], capP: [, , , 0]},
      ['1. Το PbSO₄ δίνει ιόντα', '1. PbSO₄ gives ions'], 'PbSO₄ → Pb²⁺ + SO₄²⁻',
      ['Τα SO₄²⁻ επιστρέφουν στον ηλεκτρολύτη, τα Pb²⁺ μένουν στις πλάκες. (Στην πράξη λίγο-λίγο: διαλύεται και αντιδρά αμέσως.)', 'The SO₄²⁻ go back into the electrolyte, the Pb²⁺ stay on the plates. (In practice a little at a time: it dissolves and reacts at once.)']],
    [{O1: [298, 186, 'O'], O2: [298, 244, 'O'], Pbp: [, , 'Pb'], capP: [298, 280, 'PbO₂', 1], H1: [225, 118, 'H⁺'], H2: [268, 110, 'H⁺'], H3: [225, 300, 'H⁺'], H4: [262, 300, 'H⁺'], capW1: [, , , 0], capW2: [, , , 0], e1: [329, 98, , 1], e2: [329, 74, , 1]},
      ['2. Οξείδωση στο + (τώρα άνοδος)', '2. Oxidation at the + (now the anode)'], 'Pb²⁺ + 2H₂O → PbO₂ + 4H⁺ + 2e⁻',
      ['Ο φορτιστής τραβάει 2 e⁻ από το Pb²⁺, που γίνεται Pb⁴⁺. Το νερό σπάει: τα O²⁻ ξαναφτιάχνουν PbO₂ και ελευθερώνονται 4 H⁺.', 'The charger pulls 2 e⁻ from the Pb²⁺, which becomes Pb⁴⁺. Water splits: the O²⁻ rebuild PbO₂ and 4 H⁺ are set free.']],
    [{e1: [31, 74], e2: [31, 98]},
      ['3. Ο φορτιστής σπρώχνει τα e⁻ στο −', '3. The charger pushes the e⁻ into the −'], 'e⁻: + → φορτιστής → −',
      ['Τα ίδια 2 e⁻ περνούν από τον φορτιστή, που τους δίνει ενέργεια, και φτάνουν στην αρνητική πλάκα.', 'The same 2 e⁻ pass through the charger, which gives them energy, and reach the negative plate.']],
    [{e1: [62, 215, , 0], e2: [62, 215, , 0], Pbn: [, , 'Pb'], capN: [62, 250, 'Pb', 1]},
      ['4. Αναγωγή στο − (τώρα κάθοδος)', '4. Reduction at the − (now the cathode)'], 'Pb²⁺ + 2e⁻ → Pb',
      ['Το Pb²⁺ παίρνει τα 2 e⁻ και ξαναγίνεται μεταλλικός μόλυβδος. Η πλάκα μένει αρνητική· αλλάζει μόνο το όνομα (κάθοδος).', 'The Pb²⁺ takes the 2 e⁻ and becomes metallic lead again. The plate stays negative; only its name changes (cathode).']],
    [{S1: [160, 160, 'SO₄'], H1: [140, 140, 'H'], H2: [180, 140, 'H'], S2: [190, 265, 'SO₄'], H3: [170, 245, 'H'], H4: [210, 245, 'H'], capA: [, , , 1], capB: [, , , 1]},
      ['5. Ξαναφτιάχνεται το οξύ', '5. The acid is made again'], '2H⁺ + SO₄²⁻ → H₂SO₄',
      ['Τα H⁺ ενώνονται με τα SO₄²⁻ που βγήκαν από τις πλάκες. Το οξύ επιστρέφει στον ηλεκτρολύτη.', 'The H⁺ join the SO₄²⁻ that came out of the plates. The acid is back in the electrolyte.'],
      ['SG ≈ 1,28: φορτισμένο. Αν συνεχίσεις, το ρεύμα σπάει το νερό: 2H₂O → 2H₂ + O₂ (εκρηκτικό).', 'SG ≈ 1.28: charged. Keep going and the current splits water: 2H₂O → 2H₂ + O₂ (explosive).']]
  ];
  static build(seq, start) {
    let cur = JSON.parse(JSON.stringify(start));
    return seq.map(([ch, ...rest]) => {
      for (const [k, v] of Object.entries(ch)) { const c = cur[k].slice(); v.forEach((x, i) => { if (x !== undefined) c[i] = x; }); cur[k] = c; }
      return {st: JSON.parse(JSON.stringify(cur)), rest};
    });
  }
  constructor(el) {
    this.el = el; el.classList.add('sim-box');
    this.dis = LeadAcidSim.build(LeadAcidSim.DIS, LeadAcidSim.START);
    this.chg =LeadAcidSim.build(LeadAcidSim.CHG, Object.assign(JSON.parse(JSON.stringify(this.dis[this.dis.length - 1].st)), {e1: [31, 110, 'e⁻', 0], e2: [31, 110, 'e⁻', 0]}));
    this.mode = 'd'; this.i = 0; this.timer = null;
    const btn = 'font:600 14px system-ui,sans-serif;padding:6px 12px;border:1px solid rgba(34,32,27,.4);border-radius:4px;background:#fff;color:#22201b;cursor:pointer';
    el.innerHTML = `<div class="sim-controls" style="gap:8px">
      <button type="button" data-m="d" style="${btn}">${L('Εκφόρτιση', 'Discharge')}</button>
      <button type="button" data-m="c" style="${btn}">${L('Φόρτιση', 'Charge')}</button></div>
      <svg viewBox="0 0 360 340" style="width:100%;max-width:520px;display:block;margin:0 auto" font-family="system-ui, sans-serif">${this.frame()}<g class="parts"></g></svg>
      <p style="font-size:13px;color:#5b564b;margin:4px 0 8px">${L('Pb γκρι · O κόκκινο · H πράσινο · SO₄ κίτρινο · e⁻ μωβ', 'Pb grey · O red · H green · SO₄ yellow · e⁻ purple')}</p>
      <div class="sim-controls" style="gap:8px;align-items:center">
        <button type="button" data-a="prev" style="${btn}">←</button>
        <button type="button" data-a="next" style="${btn}">${L('Επόμενο', 'Next')} →</button>
        <button type="button" data-a="play" style="${btn}">▶ ${L('Όλα', 'Play all')}</button>
        <span class="cnt" style="font-size:14px;color:#5b564b"></span></div>
      <p class="ttl" style="font-weight:700;margin:8px 0 2px"></p>
      <p class="eq" style="font-family:var(--mono, monospace);font-size:14px;margin:0 0 4px"></p>
      <p class="sim-out txt" style="margin:0"></p>
      <p class="sg" style="font-size:14px;margin:6px 0 0;color:#6b3a18"></p>`;
    this.parts(); this.wire(); this.show();
  }
  frame() {
    const ink = '#22201b', mute = '#5b564b';
    return `<path d="M31,110 V50 H329 V110" fill="none" stroke="${mute}" stroke-width="2"/>
      <g class="lamp" style="transition:opacity .6s"><circle cx="180" cy="50" r="12" fill="#fff" stroke="${mute}" stroke-width="2"/>
        <path d="M172,42 L188,58 M188,42 L172,58" stroke="${mute}" stroke-width="2"/>
        <text x="180" y="28" text-anchor="middle" font-size="13" fill="${ink}">${L('φορτίο (λάμπα)', 'load (lamp)')}</text></g>
      <g class="chg" style="transition:opacity .6s;opacity:0"><rect x="166" y="36" width="28" height="28" fill="#fffdf6"/>
        <path d="M174,42 V58" stroke="${ink}" stroke-width="2.5"/><path d="M186,36 V64" stroke="${ink}" stroke-width="2.5"/>
        <text x="180" y="28" text-anchor="middle" font-size="13" fill="${ink}">${L('φορτιστής (− αριστερά, + δεξιά)', 'charger (− left, + right)')}</text></g>
      <rect x="14" y="100" width="332" height="225" rx="4" fill="#dcebf0" stroke="rgba(34,32,27,.35)"/>
      <rect x="22" y="110" width="18" height="200" fill="#8a8f96" stroke="${ink}"/>
      <rect x="320" y="110" width="18" height="200" fill="#6b4a2e" stroke="${ink}"/>
      <text x="31" y="96" text-anchor="middle" font-size="20" font-weight="700" fill="${ink}">−</text>
      <text x="329" y="96" text-anchor="middle" font-size="20" font-weight="700" fill="${ink}">+</text>`;
  }
  parts() {
    const NS = 'http://www.w3.org/2000/svg', root = this.el.querySelector('.parts'); this.els = {};
    const mk = (id, kind, r) => {
      const g = document.createElementNS(NS, 'g'); g.style.transition = 'transform .9s ease, opacity .6s ease';
      if (r) { const c = document.createElementNS(NS, 'circle'), [f, s] = LeadAcidSim.COL[kind];
        c.setAttribute('r', r); c.setAttribute('fill', f); c.setAttribute('stroke', s); c.setAttribute('stroke-width', '1.5'); g.appendChild(c); }
      const t = document.createElementNS(NS, 'text'); t.setAttribute('text-anchor', 'middle'); t.setAttribute('dy', '4');
      t.setAttribute('font-size', r ? '11' : '13'); t.setAttribute('fill', r ? LeadAcidSim.COL[kind][1] : '#22201b');
      if (!r) t.setAttribute('font-weight', '700');
      g.appendChild(t); root.appendChild(g); this.els[id] = {g, t};
    };
    LeadAcidSim.CAPS.forEach(id => mk(id));
    Object.entries(LeadAcidSim.PARTS).forEach(([id, [kind, r]]) => mk(id, kind, r));
  }
  wire() {
    this.el.querySelectorAll('[data-m]').forEach(b => b.addEventListener('click', () => { this.stop(); this.mode = b.dataset.m; this.i = 0; this.show(); }));
    const act = {prev: () => { this.stop(); if (this.i > 0) { this.i--; this.show(); } },
      next: () => { this.stop(); this.step(); },
      play: () => { this.stop(); this.i = 0; this.show(); this.timer = setInterval(() => { if (!this.step()) this.stop(); }, 2300); }};
    this.el.querySelectorAll('[data-a]').forEach(b => b.addEventListener('click', act[b.dataset.a]));
  }
  seq() { return this.mode === 'd' ? this.dis : this.chg; }
  step() { if (this.i < this.seq().length - 1) { this.i++; this.show(); return true; } return false; }
  stop() { if (this.timer) { clearInterval(this.timer); this.timer = null; } }
  show() {
    const seq = this.seq(), s = seq[this.i], [title, eq, txt] = s.rest;
    for (const [k, [x, y, lab, o]] of Object.entries(s.st)) { const e = this.els[k];
      e.g.style.transform = `translate(${x}px, ${y}px)`; e.g.style.opacity = o; e.t.textContent = lab; }
    this.el.querySelector('.lamp').style.opacity = this.mode === 'd' ? 1 : 0;
    this.el.querySelector('.chg').style.opacity = this.mode === 'c' ? 1 : 0;
    this.el.querySelectorAll('[data-m]').forEach(b => { const on = b.dataset.m === this.mode;
      b.style.background = on ? '#b8622b' : '#fff'; b.style.color = on ? '#fff' : '#22201b'; });
    this.el.querySelector('.ttl').textContent = L(...title);
    this.el.querySelector('.eq').textContent = eq.replace('φορτίο', L('φορτίο', 'load')).replace('φορτιστής', L('φορτιστής', 'charger'));
    this.el.querySelector('.txt').textContent = L(...txt);
    let sg = null; for (let j = this.i; j >= 0; j--) if (seq[j].rest[3]) { sg = seq[j].rest[3]; break; }
    this.el.querySelector('.sg').textContent = sg ? L(...sg) : '';
    this.el.querySelector('.cnt').textContent = `${this.i + 1} / ${seq.length}`;
  }
}

const Sims = {
  kinds: {skin: SkinSim, paschen: PaschenSim, antenna: AntennaSim, leadacid: LeadAcidSim},
  mount(root) { root.querySelectorAll('[data-sim]').forEach(el => { const K = Sims.kinds[el.dataset.sim]; if (K) new K(el); }); }
};
