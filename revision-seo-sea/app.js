(function () {
'use strict';

/* ───────── utilitaires ───────── */
var D = window.D;
var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
var esc = function (s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); };
var strip = function (h) { return String(h).replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/\s+/g, ' ').trim(); };
var norm = function (s) { return String(s).normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase(); };
var shuffle = function (a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
var pick = function (a) { return a[Math.floor(Math.random() * a.length)]; };
var fmt = function (n, d) { return Number(n).toLocaleString('fr-FR', { minimumFractionDigits: d || 0, maximumFractionDigits: d || 0 }); };
var view = $('#view');
var searchInput = $('#q');

/* ───────── état enregistré dans le navigateur ───────── */
var KEY = 'seosea-v1';
function blank() { return { quiz: {}, cards: {}, read: {}, exams: [], cas: {}, grid: {}, blocs: {}, drills: {}, lex: {}, examDate: '' }; }
var S = blank();
try { var raw = localStorage.getItem(KEY); if (raw) { var parsed = JSON.parse(raw); for (var k in parsed) S[k] = parsed[k]; } } catch (e) {}
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) {} }

/* ───────── données à plat ───────── */
var QCM = [], CARDS = [];
Object.keys(D.qcm).forEach(function (s) { D.qcm[s].forEach(function (r, i) { QCM.push({ id: 'q' + s + '-' + i, s: +s, q: r[0], opts: r.slice(1, 5), e: r[5] }); }); });
Object.keys(D.cards).forEach(function (s) { D.cards[s].forEach(function (r, i) { CARDS.push({ id: 'c' + s + '-' + i, s: +s, q: r[0], a: r[1] }); }); });
(D.sure || []).forEach(function (r, i) { CARDS.push({ id: 'k' + i, s: r[2], q: r[0], a: r[1], sure: true }); });
var LEX = (window.LEX ? window.LEX.terms : []).map(function (r) {
  return { id: 'l-' + norm(r[0]).replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''), t: r[0], f: r[1], d: r[2], c: r[3], s: r[4], n: norm(r[0] + ' ' + strip(r[1]) + ' ' + strip(r[2])) + ' ' + norm(r[0]).replace(/[^a-z0-9]/g, '') };
});
var LCAT = window.LEX ? window.LEX.cats : [];
var lbox = function (w) { return S.lex[w.id] || 0; };
var lexKnown = function () { return LEX.filter(function (w) { return lbox(w) >= 2; }).length; };
var seqOf = function (n) { return D.seq.filter(function (x) { return x.id === n; })[0]; };
var box = function (c) { return S.cards[c.id] || 0; };
var lastOk = function (q) { return !!(S.quiz[q.id] && S.quiz[q.id].last); };
function mastery(n) {
  var qs = QCM.filter(function (x) { return x.s === n; }), cs = CARDS.filter(function (x) { return x.s === n; });
  var done = qs.filter(lastOk).length + cs.filter(function (c) { return box(c) >= 2; }).length;
  return Math.round(100 * done / (qs.length + cs.length));
}
function globalMastery() {
  var done = QCM.filter(lastOk).length + CARDS.filter(function (c) { return box(c) >= 2; }).length;
  return Math.round(100 * done / (QCM.length + CARDS.length));
}
function record(id, good) { var r = S.quiz[id] || { ok: 0, ko: 0 }; if (good) r.ok++; else r.ko++; r.last = !!good; S.quiz[id] = r; save(); }
function daysLeft() {
  if (!S.examDate) return null;
  var d = new Date(S.examDate + 'T00:00:00'); if (isNaN(d)) return null;
  var t = new Date(); t.setHours(0, 0, 0, 0);
  return Math.round((d - t) / 86400000);
}

/* ───────── Claude (correction et explications), si disponible ───────── */
var ask = null;
function initAI() {
  try {
    if (window.claude && typeof window.claude.use === 'function') {
      window.claude.use('sample').then(function (s) { if (s) { ask = s; document.body.classList.add('has-ai'); } }).catch(function () {});
      return true;
    }
  } catch (e) {}
  return false;
}
if (!initAI()) window.addEventListener('load', function () { if (!initAI()) setTimeout(initAI, 1500); });

function runAI(prompt, out, btn) {
  if (!ask) return;
  btn.disabled = true; out.hidden = false; out.textContent = 'Claude réfléchit…';
  ask(prompt, { cache: false, onText: function (p) { if (p && p.text) out.textContent = p.text; } })
    .then(function (r) {
      if (r && r.text) out.textContent = r.text;
      if (r && r.truncated) out.textContent += '\n\n(Réponse coupée : relance la demande pour la suite.)';
    })
    .catch(function (err) {
      var c = err && err.code;
      if (c === 'not_granted') { ask = null; document.body.classList.remove('has-ai'); out.textContent = "L'aide de Claude n'est pas disponible ici. Sers-toi du corrigé type et de la grille."; }
      else if (c === 'rate_limited') out.textContent = 'Trop de demandes pour le moment. Réessaie dans quelques minutes.';
      else out.textContent = "La demande n'a pas abouti. Réessaie.";
    })
    .then(function () { btn.disabled = false; });
}

/* ───────── navigation ───────── */
var A = {}, C = {}, cur = 'tout', tick = null;
function stopTick() { if (tick) { clearInterval(tick); tick = null; } }
function setTab(t) {
  cur = t;
  $$('.tabs a, .bbar a').forEach(function (a) { a.classList.toggle('on', a.dataset.tab === t || (' ' + (a.dataset.also || '') + ' ').indexOf(' ' + t + ' ') >= 0); });
}
view.addEventListener('click', function (e) { var b = e.target.closest('[data-act]'); if (b && A[b.dataset.act]) A[b.dataset.act](b, e); });
view.addEventListener('change', function (e) { var b = e.target.closest('[data-chg]'); if (b && C[b.dataset.chg]) C[b.dataset.chg](b, e); });
view.addEventListener('input', function (e) { var b = e.target.closest('[data-inp]'); if (b && C[b.dataset.inp]) C[b.dataset.inp](b, e); });
view.addEventListener('submit', function (e) { e.preventDefault(); var b = e.target.closest('[data-sub]'); if (b && A[b.dataset.sub]) A[b.dataset.sub](b, e); });

function route() {
  stopTick(); A = {}; C = {}; QS = null; CS = null; LC = null;
  var h = (location.hash || '#tout').slice(1), m;
  if ((m = /^fiche-(\d)$/.exec(h))) viewFiche(+m[1]);
  else if ((m = /^cartes-(\d)$/.exec(h))) viewCards(+m[1]);
  else if (h === 'cartes') viewCards(0);
  else if (h === 'cartes-controle') viewCards('sure');
  else if (h === 'controle') viewSure();
  else if (h === 'lexique-cartes') viewLexCards();
  else if (h === 'lexique') viewLex();
  else if ((m = /^qcm-(\d)$/.exec(h))) startQuiz('seq', +m[1]);
  else if (h === 'qcm') viewQuizMenu();
  else if (h === 'entrainement') viewDrills();
  else if ((m = /^cas-(\d)$/.exec(h))) viewCase(+m[1]);
  else if (h === 'cas') viewCases();
  else if (h === 'evaluations') viewEval();
  else if (h === 'plus') viewPlus();
  else viewHome();
  window.scrollTo(0, 0);
}
window.addEventListener('hashchange', route);
document.addEventListener('click', function (e) {
  var a = e.target.closest ? e.target.closest('a[href^="#"]') : null; if (!a) return;
  var href = a.getAttribute('href');
  if (href === '#tout' && a.closest('.top')) searchInput.value = '';
  if (href === (location.hash || '#tout')) { e.preventDefault(); route(); }
});
$('#searchForm').addEventListener('submit', function (e) { e.preventDefault(); });
searchInput.addEventListener('input', function () {
  var h = (location.hash || '#tout').slice(1);
  if (h !== 'tout' && h !== '') location.hash = 'tout'; else { A = {}; C = {}; viewHome(); }
});

/* ───────── accueil : la page de résultats ───────── */
var INDEX = [];
D.seq.forEach(function (s) {
  s.blocks.forEach(function (b) { INDEX.push({ kind: 'Fiche ' + s.id, title: b.h, text: strip(b.html), href: '#fiche-' + s.id }); });
  INDEX.push({ kind: 'Fiche ' + s.id, title: 'À retenir : ' + s.title, text: s.keep.join(' '), href: '#fiche-' + s.id });
});
CARDS.forEach(function (c) { INDEX.push({ kind: 'Carte', title: c.q, text: strip(c.a), href: '#cartes-' + c.s }); });
LEX.forEach(function (w) { INDEX.push({ kind: 'Lexique', title: w.t + (w.f ? ' · ' + strip(w.f) : ''), text: strip(w.d), href: '#lexique', word: norm(w.t) }); });
INDEX.forEach(function (it) { it.nt = norm(it.title); it.nx = norm(it.text) + (it.word ? ' ' + it.word.replace(/[^a-z0-9]/g, '') : ''); });

function urlLine(s) {
  return '<div class="res-url"><span class="fav">' + s.id + '</span><span>revision › ' + s.jour + ' › ' + s.slug + '</span>' +
    (s.type === 'sea' ? '<span class="spons">Sponsorisé · séquence SEA</span>' : '') + '</div>';
}
function nextStep() {
  var unread = D.seq.filter(function (s) { return !S.read[s.id]; })[0];
  if (unread) return { t: 'Lire la fiche ' + unread.id, d: unread.title, href: '#fiche-' + unread.id };
  var weak = D.seq.slice().sort(function (a, b) { return mastery(a.id) - mastery(b.id); })[0];
  if (mastery(weak.id) < 80) return { t: 'Renforcer la séquence ' + weak.id, d: weak.title + ' (' + mastery(weak.id) + ' % maîtrisé)', href: '#qcm-' + weak.id };
  return { t: 'Passer un examen blanc', d: '20 questions en 30 minutes, comme le jour J', href: '#qcm' };
}
function examPanel() {
  var d = daysLeft(), cd = '';
  if (d !== null) cd = d > 1 ? '<div><span class="big">J-' + d + '</span> <span class="muted small">avant l\'évaluation</span></div>'
    : d === 1 ? '<div><span class="big">Demain</span></div>' : d === 0 ? '<div><span class="big">Aujourd\'hui</span></div>'
    : '<p class="muted small">La date enregistrée est passée.</p>';
  return cd + '<label for="examDate" class="small">Date de ton évaluation</label><div><input type="date" id="examDate" data-chg="date" value="' + esc(S.examDate || '') + '"></div>';
}
function viewHome() {
  setTab('tout');
  var q = searchInput.value.trim();
  C.date = function (el) { S.examDate = el.value; save(); viewHome(); };
  if (q.length >= 2) return renderSearch(q);
  var g = globalMastery(), ns = nextStep();
  var paa = shuffle(CARDS).sort(function (a, b) { return box(a) - box(b); }).slice(0, 4);
  var last = S.exams[S.exams.length - 1];
  view.innerHTML =
    '<div class="serp"><div>' +
      '<p class="count">Environ ' + D.seq.length + ' séquences, ' + CARDS.length + ' cartes, ' + QCM.length + ' questions de QCM et ' + LEX.length + ' mots de lexique</p>' +
      '<section class="feat"><p class="eyebrow">Extrait optimisé · annoncé pour le contrôle</p><h2><a href="#controle">' + SURE.length + ' questions à savoir par cœur</a></h2>' +
        '<ol>' + SURE.map(function (c) { return '<li>' + c.q + '</li>'; }).join('') + '</ol>' +
        '<div class="row"><a class="btn" href="#controle">Voir les réponses</a><a class="btn ghost" href="#cartes-controle">M\'entraîner en cartes</a></div></section>' +
      D.seq.map(function (s) {
        var m = mastery(s.id), nq = QCM.filter(function (x) { return x.s === s.id; }).length, nc = CARDS.filter(function (x) { return x.s === s.id; }).length;
        return '<article class="res">' + urlLine(s) +
          '<h2><a href="#fiche-' + s.id + '">' + s.title + '</a></h2><p>' + s.desc + '</p>' +
          '<div class="sitelinks"><a href="#fiche-' + s.id + '">Fiche' + (S.read[s.id] ? ' (lue)' : '') + '</a><a href="#cartes-' + s.id + '">Cartes (' + nc + ')</a><a href="#qcm-' + s.id + '">QCM (' + nq + ')</a>' +
          '<span class="prog"><span class="meter"><i style="width:' + m + '%"></i></span> ' + m + ' % maîtrisé</span></div></article>';
      }).join('') +
      '<section class="paa"><h3>Autres questions posées</h3>' +
      paa.map(function (c) { return '<details class="qa"><summary>' + c.q + '</summary><div class="ans">' + c.a + '</div></details>'; }).join('') +
      '<p class="small" style="margin-top:12px"><a href="#cartes">Toutes les questions de cours</a></p></section>' +
    '</div>' +
    '<aside class="kp">' +
      '<div><h3>SEO &amp; SEA</h3><p class="muted small">Module SYSA727 · 3 journées · 3 notes</p></div>' +
      '<div><h4>Ta note finale</h4><div class="weights" role="img" aria-label="Cas écrit 50 %, QCM 25 %, oral de groupe 25 %"><i class="w-cas"></i><i class="w-qcm"></i><i class="w-oral"></i></div>' +
        '<ul class="wl"><li><span class="dot" style="background:var(--accent)"></span><b>50 %</b> Cas écrit individuel, environ 1 h</li><li><span class="dot" style="background:var(--ink)"></span><b>25 %</b> QCM individuel, environ 30 min</li><li><span class="dot" style="background:var(--muted)"></span><b>25 %</b> Oral de groupe, 15 + 5 min</li></ul>' +
        '<p class="small" style="margin-top:8px"><a href="#evaluations">Que faire pour chaque épreuve</a></p></div>' +
      '<div><h4>Ta progression</h4><div class="row" style="gap:12px"><span class="big">' + g + ' %</span><span class="muted small">du cours maîtrisé' + (last ? '<br>Dernier examen blanc : ' + fmt(last.good / last.n * 20, 1) + ' / 20' : '') + '</span></div><div class="meter wide" style="margin-top:10px"><i style="width:' + g + '%"></i></div></div>' +
      '<div><h4>Lexique</h4><p><b>' + lexKnown() + ' / ' + LEX.length + '</b> mots sus</p><p class="small" style="margin-top:6px"><a href="#lexique-cartes">Réviser les mots en cartes</a> · <a href="#lexique">Tout le lexique</a></p></div>' +
      '<div><h4>Prochaine étape</h4><p><b>' + ns.t + '</b></p><p class="muted small">' + ns.d + '</p><p style="margin-top:10px"><a class="btn" href="' + ns.href + '">C\'est parti</a></p></div>' +
      '<div class="stack" style="gap:8px">' + examPanel() + '</div>' +
    '</aside></div>';
}
function renderSearch(q) {
  var terms = norm(q).split(/\s+/).filter(Boolean);
  var res = INDEX.map(function (it) {
    var sc = 0;
    for (var i = 0; i < terms.length; i++) {
      var inT = it.nt.indexOf(terms[i]) >= 0, inX = it.nx.indexOf(terms[i]) >= 0;
      if (!inT && !inX) return null;
      sc += inT ? 3 : 1;
    }
    if (it.word) sc += it.word === terms.join(' ') ? 20 : it.word.indexOf(terms[0]) === 0 ? 4 : 0;
    return { it: it, sc: sc };
  }).filter(Boolean).sort(function (a, b) { return b.sc - a.sc; }).slice(0, 24);
  view.innerHTML = '<div class="fiche">' +
    '<p class="count">' + (res.length ? res.length + ' résultat' + (res.length > 1 ? 's' : '') + ' pour « ' + esc(q) + ' »' : 'Aucun résultat pour « ' + esc(q) + ' ». Essaie un mot du cours : canonical, intention, ROAS, hreflang…') + '</p>' +
    res.map(function (r) {
      var it = r.it, t = it.text, i = norm(t).indexOf(terms[0]), start = Math.max(0, i - 70);
      var snip = (start > 0 ? '… ' : '') + t.slice(start, start + 260) + (t.length > start + 260 ? ' …' : '');
      return '<article class="res"><div class="res-url"><span>' + it.kind + '</span></div><h2><a href="' + it.href + '">' + esc(it.title) + '</a></h2><p>' + esc(snip) + '</p></article>';
    }).join('') + '</div>';
}

/* ───────── fiche de cours ───────── */
function viewFiche(n) {
  var s = seqOf(n); if (!s) return viewHome();
  setTab('tout');
  if (!S.read[n]) { S.read[n] = true; save(); }
  var prev = seqOf(n - 1), next = seqOf(n + 1);
  view.innerHTML = '<article class="fiche">' +
    '<a class="back" href="#tout">← Tous les résultats</a>' + urlLine(s) +
    '<h1>' + s.title + '</h1><p class="lead">' + s.desc + '</p>' +
    s.blocks.map(function (b) { return '<section><h2>' + b.h + '</h2>' + b.html + '</section>'; }).join('') +
    '<div class="keep"><h2>À retenir</h2><ul>' + s.keep.map(function (k) { return '<li>' + k + '</li>'; }).join('') + '</ul></div>' +
    '<div class="memo"><h2>Pour mémoriser</h2><p>' + s.memo + '</p></div>' +
    '<div class="row" style="margin-top:22px"><a class="btn" href="#cartes-' + n + '">Réviser les cartes</a><a class="btn ghost" href="#qcm-' + n + '">Faire le QCM</a></div>' +
    '<div class="ai-only"><form class="ai-box" data-sub="askFiche"><h2>Un point pas clair ?</h2><label for="aiq" class="small muted" style="font-weight:400">Pose ta question, Claude te répond à partir de cette fiche.</label>' +
      '<div class="row" style="margin-top:8px"><input type="text" id="aiq" style="flex:1 1 240px;min-width:0" placeholder="Ex. : c\'est quoi la différence entre canonical et noindex ?"><button class="btn" type="submit" id="aibtn">Demander</button></div>' +
      '<div class="ai-out" id="aiout" hidden></div></form></div>' +
    '<nav class="pn">' + (prev ? '<a href="#fiche-' + prev.id + '">← ' + prev.title + '</a>' : '<span></span>') + (next ? '<a href="#fiche-' + next.id + '" style="text-align:right">' + next.title + ' →</a>' : '<a href="#evaluations" style="text-align:right">Mes évaluations →</a>') + '</nav>' +
    '</article>';
  A.askFiche = function () {
    var qv = $('#aiq').value.trim(); if (!qv) return;
    var ctx = s.blocks.map(function (b) { return b.h + ' : ' + strip(b.html); }).join('\n') + '\nÀ retenir : ' + s.keep.join(' ');
    runAI("Tu es un tuteur pour un étudiant d'école de commerce qui révise un cours de SEO et SEA. Voici la fiche de la séquence « " + s.title + " » :\n\n" + ctx +
      "\n\nQuestion de l'étudiant : " + qv + "\n\nRéponds en français, en le tutoyant, simplement, en 8 lignes maximum, avec un exemple concret. Appuie-toi sur la fiche ; si la réponse dépasse le cours, dis-le en une phrase. Texte brut, sans markdown ni astérisques.", $('#aiout'), $('#aibtn'));
  };
}

/* ───────── cartes (questions de cours) ───────── */
var CS = null;
function viewCards(f) { setTab('cartes'); CS = { f: f || 0 }; deal(); }
function cardPool() { return CARDS.filter(function (c) { return CS.f === 'sure' ? c.sure : (!CS.f || c.s === CS.f); }); }
function deal() {
  CS.list = shuffle(cardPool()).sort(function (a, b) { return box(a) - box(b); }).slice(0, 10);
  CS.i = 0; CS.shown = false; CS.n = CS.list.length; drawCards();
}
function drawCards() {
  var pool = cardPool(), b = [0, 0, 0];
  pool.forEach(function (c) { var x = box(c); b[x >= 2 ? 2 : x]++; });
  var chips = '<a class="chip' + (!CS.f ? ' on' : '') + '" href="#cartes">Toutes</a><a class="chip' + (CS.f === 'sure' ? ' on' : '') + '" href="#cartes-controle">Contrôle (' + CARDS.filter(function (c) { return c.sure; }).length + ')</a>' + D.seq.map(function (s) { return '<a class="chip' + (CS.f === s.id ? ' on' : '') + '" href="#cartes-' + s.id + '" title="' + esc(s.title) + '">Séq. ' + s.id + '</a>'; }).join('');
  var head = '<h1 class="page-h">Questions de cours</h1><p class="lead">Réponds dans ta tête ou à voix haute, puis retourne la carte. Les cartes à revoir reviennent en premier.</p>' +
    '<div class="row" style="margin:16px 0 12px">' + chips + '</div>' +
    '<div class="boxes"><span>À revoir : ' + b[0] + '</span><span>En cours : ' + b[1] + '</span><span>Maîtrisées : ' + b[2] + ' / ' + pool.length + '</span></div>';
  var body;
  if (CS.i >= CS.list.length) {
    body = '<div class="card" style="align-items:flex-start;justify-content:center"><div class="cq">Série terminée</div><p class="muted">' + b[2] + ' cartes maîtrisées sur ' + pool.length + (CS.f === 'sure' ? ' dans cette série' : CS.f ? ' dans cette séquence' : '') + '.</p>' +
      '<div class="row"><button class="btn" data-act="deal">Série suivante</button><a class="btn ghost" href="#qcm' + (typeof CS.f === 'number' && CS.f ? '-' + CS.f : '') + '">Passer au QCM</a></div></div>';
  } else {
    var c = CS.list[CS.i], s = seqOf(c.s);
    body = '<p class="eyebrow" style="margin:18px 0 8px">Carte ' + Math.min(CS.i + 1, CS.list.length) + ' / ' + CS.list.length + ' · séquence ' + c.s + ' · ' + s.title + '</p>' +
      '<div class="card"><div class="cq">' + c.q + '</div>' +
      (CS.shown
        ? '<div class="ca">' + c.a + '</div><div class="rate"><button class="r0" data-act="rate" data-r="0">À revoir<small>touche 1</small></button><button class="r1" data-act="rate" data-r="1">Presque<small>touche 2</small></button><button class="r2" data-act="rate" data-r="2">Je savais<small>touche 3</small></button></div>'
        : '<div style="margin-top:auto"><button class="btn" data-act="reveal">Voir la réponse</button> <span class="muted small" style="margin-left:8px">ou barre d\'espace</span></div>') +
      '</div>';
  }
  view.innerHTML = '<div class="narrow">' + head + body + '</div>';
  A.reveal = function () { CS.shown = true; drawCards(); };
  A.deal = deal;
  A.rate = function (btn) {
    var c = CS.list[CS.i], x = box(c), r = +btn.dataset.r;
    if (r === 0) { S.cards[c.id] = 0; if (CS.list.length < 30) CS.list.push(c); }
    else if (r === 1) S.cards[c.id] = 1;
    else S.cards[c.id] = Math.min(3, Math.max(x, 1) + 1);
    save(); CS.i++; CS.shown = false; drawCards();
  };
}

/* ───────── lexique : tous les mots du cours ───────── */
var LX = { c: -1, q: '', dir: 0 }, LC = null;
function lexPool() { return LEX.filter(function (w) { return LX.c < 0 || w.c === LX.c; }); }
function lexChips() {
  return '<div class="chips" role="group" aria-label="Thèmes"><button class="chip' + (LX.c < 0 ? ' on' : '') + '" data-act="lcat" data-c="-1">Tous (' + LEX.length + ')</button>' +
    LCAT.map(function (n, i) { return '<button class="chip' + (LX.c === i ? ' on' : '') + '" data-act="lcat" data-c="' + i + '">' + n + '</button>'; }).join('') + '</div>';
}
function viewLex() {
  setTab('lexique');
  view.innerHTML = '<h1 class="page-h">Lexique</h1><p class="lead">Les ' + LEX.length + ' mots du cours avec leur définition. Lis-les ici, puis teste-toi avec les cartes à retourner.</p>' +
    '<div class="row" style="margin:16px 0 14px"><a class="btn" href="#lexique-cartes">Réviser en cartes</a><span class="muted small" id="lexsus"></span></div>' +
    '<input type="text" inputmode="search" id="lexq" class="lexq" data-inp="lq" placeholder="Filtrer : canonical, CPA, hreflang…" aria-label="Filtrer le lexique" autocomplete="off" value="' + esc(LX.q) + '">' +
    lexChips() + '<div id="lexlist"></div>';
  drawLexList();
  A.lcat = function (b) { LX.c = +b.dataset.c; $$('.chips .chip').forEach(function (x) { x.classList.toggle('on', x === b); }); drawLexList(); };
  C.lq = function (el) { LX.q = el.value; drawLexList(); };
}
function drawLexList() {
  var q = norm(LX.q.trim());
  var list = lexPool().filter(function (w) { return !q || w.n.indexOf(q) >= 0; })
    .sort(function (a, b) { return a.t.replace(/^\W+/, '').localeCompare(b.t.replace(/^\W+/, ''), 'fr', { sensitivity: 'base' }); });
  $('#lexsus').textContent = lexKnown() + ' / ' + LEX.length + ' mots sus';
  $('#lexlist').innerHTML = list.length
    ? '<p class="count" style="margin-top:10px">' + list.length + ' mot' + (list.length > 1 ? 's' : '') + '</p><dl class="lex">' + list.map(function (w) {
        return '<div class="lx' + (lbox(w) >= 2 ? ' su' : '') + '"><dt><span class="lt">' + esc(w.t) + '</span>' + (w.f ? '<span class="lf">' + w.f + '</span>' : '') + '</dt>' +
          '<dd>' + w.d + '<a class="lseq" href="#fiche-' + w.s + '">Fiche ' + w.s + '</a></dd></div>';
      }).join('') + '</dl>'
    : '<p class="muted" style="margin-top:18px">Aucun mot ne correspond. Essaie un autre terme ou un autre thème.</p>';
}
function viewLexCards() { setTab('lexique'); lexDeal(); }
function lexDeal() {
  LC = { list: shuffle(lexPool()).sort(function (a, b) { return lbox(a) - lbox(b); }).slice(0, 12), i: 0, on: false };
  drawLexCards();
}
function maskWord(w) {
  if (w.t.length < 4) return w.d;
  return w.d.replace(new RegExp(w.t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'gi'), '•••');
}
function drawLexCards() {
  var pool = lexPool(), b = [0, 0, 0];
  pool.forEach(function (w) { var x = lbox(w); b[x >= 2 ? 2 : x]++; });
  var head = '<a class="back" href="#lexique">← Tout le lexique</a><h1 class="page-h">Cartes du lexique</h1>' +
    '<p class="lead">Touche la carte pour la retourner, puis dis si tu savais. Les mots à revoir reviennent en premier.</p>' + lexChips() +
    '<div class="row" style="margin:6px 0 12px"><div class="seg" role="group" aria-label="Sens des cartes"><button class="' + (LX.dir ? '' : 'on') + '" data-act="ldir" data-d="0">Mot → définition</button><button class="' + (LX.dir ? 'on' : '') + '" data-act="ldir" data-d="1">Définition → mot</button></div></div>' +
    '<div class="boxes"><span>À revoir : ' + b[0] + '</span><span>En cours : ' + b[1] + '</span><span>Sus : ' + b[2] + ' / ' + pool.length + '</span></div>';
  var body;
  if (LC.i >= LC.list.length) {
    body = '<div class="card" style="align-items:flex-start;justify-content:center;margin-top:14px"><div class="cq">Série terminée</div><p class="muted">' + b[2] + ' mots sus sur ' + pool.length + (LX.c >= 0 ? ' dans ce thème' : '') + '.</p>' +
      '<div class="row"><button class="btn" data-act="ldeal">Série suivante</button><a class="btn ghost" href="#lexique">Voir le lexique</a></div></div>';
  } else {
    var w = LC.list[LC.i];
    var word = '<div class="lw' + (w.t.length > 20 ? ' long' : '') + '">' + esc(w.t) + '</div>';
    var full = w.f ? '<div class="lf">' + w.f + '</div>' : '';
    var recto = LX.dir
      ? '<span class="eyebrow">Quel mot correspond ?</span><div class="ld">' + maskWord(w) + '</div>'
      : '<span class="eyebrow">' + LCAT[w.c] + '</span>' + word;
    var verso = LX.dir
      ? '<span class="eyebrow">' + LCAT[w.c] + '</span>' + word + full
      : '<span class="eyebrow">' + esc(w.t) + '</span>' + full + '<div class="ld">' + w.d + '</div>';
    body = '<p class="eyebrow" style="margin:16px 0 0">Carte ' + (LC.i + 1) + ' / ' + LC.list.length + '</p>' +
      '<div class="flip' + (LC.on ? ' on' : '') + '" role="button" tabindex="0" data-act="flip" aria-label="Retourner la carte"><div class="flip-in">' +
        '<div class="face">' + recto + '<span class="tap">Touche pour retourner</span></div>' +
        '<div class="face verso">' + verso + '<span class="tap">Touche pour revenir</span></div>' +
      '</div></div>' +
      '<div class="rate" id="lrate" style="margin-top:12px"' + (LC.on ? '' : ' hidden') + '><button class="r0" data-act="lrate" data-r="0">À revoir<small>touche 1</small></button><button class="r1" data-act="lrate" data-r="1">Presque<small>touche 2</small></button><button class="r2" data-act="lrate" data-r="2">Je savais<small>touche 3</small></button></div>' +
      '<p class="muted small" id="lhint" style="margin-top:12px"' + (LC.on ? ' hidden' : '') + '>Réponds dans ta tête avant de retourner. Au clavier : barre d\'espace.</p>' +
      '<p class="small" style="margin-top:12px"><a href="#fiche-' + w.s + '">Revoir la fiche ' + w.s + '</a></p>';
  }
  view.innerHTML = '<div class="narrow lexcards">' + head + body + '</div>';
  A.flip = function () {
    LC.on = !LC.on; var f = $('.flip'); if (!f) return;
    f.classList.toggle('on', LC.on); $('#lrate').hidden = !LC.on; $('#lhint').hidden = LC.on;
  };
  A.lcat = function (b2) { LX.c = +b2.dataset.c; lexDeal(); };
  A.ldir = function (b2) { LX.dir = +b2.dataset.d; LC.on = false; drawLexCards(); };
  A.ldeal = lexDeal;
  A.lrate = function (btn) {
    var w2 = LC.list[LC.i], x = lbox(w2), r = +btn.dataset.r;
    if (r === 0) { S.lex[w2.id] = 0; if (LC.list.length < 36) LC.list.push(w2); }
    else if (r === 1) S.lex[w2.id] = 1;
    else S.lex[w2.id] = Math.min(3, Math.max(x, 1) + 1);
    save(); LC.i++; LC.on = false; drawLexCards();
  };
}

/* ───────── QCM ───────── */
var QS = null;
function viewQuizMenu() {
  setTab('qcm');
  var errs = QCM.filter(function (q) { return S.quiz[q.id] && S.quiz[q.id].last === false; }).length;
  var last = S.exams[S.exams.length - 1];
  view.innerHTML = '<h1 class="page-h">QCM</h1><p class="lead">Le QCM individuel compte pour 25 % de la note et dure environ 30 minutes. Il porte sur les 5 parties du programme.</p>' +
    '<div class="modes" style="margin-top:20px">' +
      '<div class="mode hot"><span class="tag">Comme le jour J</span><h3>Examen blanc</h3><p>20 questions tirées dans tout le cours, 30 minutes, correction à la fin.' + (last ? ' Dernière note : ' + fmt(last.good / last.n * 20, 1) + ' / 20.' : '') + '</p><button class="btn" data-act="go" data-m="exam">Commencer</button></div>' +
      '<div class="mode"><h3>10 questions au hasard</h3><p>Un tour rapide, avec l\'explication après chaque réponse.</p><button class="btn ghost" data-act="go" data-m="mix">Lancer</button></div>' +
      '<div class="mode"><h3>Mes erreurs</h3><p>' + (errs ? errs + ' question' + (errs > 1 ? 's' : '') + ' ratée' + (errs > 1 ? 's' : '') + ' la dernière fois.' : 'Aucune erreur enregistrée pour le moment.') + '</p><button class="btn ghost" data-act="go" data-m="err"' + (errs ? '' : ' disabled') + '>Les refaire</button></div>' +
    '</div>' +
    '<div class="panel" style="margin-top:22px"><h2 class="h2">Par séquence</h2><ul class="seqlist">' +
    D.seq.map(function (s) {
      var qs = QCM.filter(function (x) { return x.s === s.id; }), ok = qs.filter(lastOk).length;
      return '<li><span class="fav">' + s.id + '</span><span class="nm">' + s.title + '</span><span class="st"><span class="meter"><i style="width:' + Math.round(100 * ok / qs.length) + '%"></i></span> ' + ok + ' / ' + qs.length + '</span><a class="btn ghost" href="#qcm-' + s.id + '">Lancer</a></li>';
    }).join('') + '</ul></div>';
  A.go = function (b) { startQuiz(b.dataset.m); window.scrollTo(0, 0); };
}
function startQuiz(mode, arg) {
  setTab('qcm');
  var list;
  if (mode === 'seq') list = shuffle(QCM.filter(function (q) { return q.s === arg; }));
  else if (mode === 'err') list = shuffle(QCM.filter(function (q) { return S.quiz[q.id] && S.quiz[q.id].last === false; })).slice(0, 20);
  else if (mode === 'mix') list = shuffle(QCM).slice(0, 10);
  else { list = []; D.seq.forEach(function (s) { list = list.concat(shuffle(QCM.filter(function (q) { return q.s === s.id; })).slice(0, 3)); }); list = shuffle(list).slice(0, 20); }
  if (!list.length) return viewQuizMenu();
  QS = { mode: mode, arg: arg, exam: mode === 'exam', i: 0, endAt: mode === 'exam' ? Date.now() + 30 * 60000 : 0,
    list: list.map(function (q) { return { q: q, order: shuffle([0, 1, 2, 3]), pick: null }; }) };
  if (QS.exam) tick = setInterval(function () {
    var el = $('#timer'), left = QS ? QS.endAt - Date.now() : 0;
    if (!QS) return stopTick();
    if (left <= 0) return finishQuiz();
    if (el) { el.textContent = clock(left); el.classList.toggle('low', left < 5 * 60000); }
  }, 500);
  drawQ();
}
function clock(ms) { var s = Math.max(0, Math.ceil(ms / 1000)); return Math.floor(s / 60) + ':' + ('0' + (s % 60)).slice(-2); }
function drawQ() {
  var it = QS.list[QS.i], q = it.q, n = QS.list.length, answered = it.pick !== null, reveal = answered && !QS.exam, lastQ = QS.i === n - 1;
  var title = QS.exam ? 'Examen blanc' : QS.mode === 'seq' ? 'Séquence ' + QS.arg + ' · ' + seqOf(QS.arg).title : QS.mode === 'err' ? 'Mes erreurs' : '10 questions au hasard';
  view.innerHTML = '<div class="narrow">' +
    '<div class="qhead"><span class="eyebrow">' + title + '</span>' + (QS.exam ? '<span class="timer" id="timer" aria-label="Temps restant">' + clock(QS.endAt - Date.now()) + '</span>' : '<a class="small" href="#qcm">Quitter</a>') + '</div>' +
    '<div class="meter wide"><i style="width:' + Math.round(100 * (QS.i + (answered ? 1 : 0)) / n) + '%"></i></div>' +
    '<p class="muted small" style="margin-top:12px">Question ' + (QS.i + 1) + ' / ' + n + (QS.exam || QS.mode === 'seq' ? '' : ' · séquence ' + q.s) + '</p>' +
    '<h1 class="qtext">' + esc(q.q) + '</h1><div class="opts">' +
    it.order.map(function (o, k) {
      var cls = 'opt';
      if (reveal) { if (o === 0) cls += ' good'; else if (o === it.pick) cls += ' bad'; }
      else if (QS.exam && it.pick === o) cls += ' sel';
      return '<button class="' + cls + '" data-act="pick" data-k="' + k + '"' + (reveal ? ' disabled' : '') + '><span class="k">' + 'ABCD'[k] + '</span><span>' + esc(q.opts[o]) + '</span></button>';
    }).join('') + '</div>' +
    (reveal ? '<div class="fb ' + (it.pick === 0 ? 'good' : 'bad') + '" role="status"><b>' + (it.pick === 0 ? 'Bonne réponse' : 'Pas tout à fait') + '</b>' + esc(q.e) + '</div>' : '') +
    '<div class="row" style="margin-top:18px;justify-content:space-between">' +
      (QS.exam ? '<button class="btn ghost" data-act="stop">Terminer maintenant</button>' : '<a class="small" href="#fiche-' + q.s + '">Revoir la fiche ' + q.s + '</a>') +
      (reveal || QS.exam ? '<button class="btn" id="nextBtn" data-act="next"' + (QS.exam && !answered ? ' disabled' : '') + '>' + (lastQ ? 'Voir le résultat' : 'Question suivante') + '</button>' : '') +
    '</div></div>';
  A.pick = function (b) {
    if (it.pick !== null && !QS.exam) return;
    it.pick = it.order[+b.dataset.k];
    if (!QS.exam) record(q.id, it.pick === 0);
    drawQ();
    var nb = $('#nextBtn'); if (nb && !QS.exam) nb.focus();
  };
  A.next = function () { if (QS.i >= n - 1) return finishQuiz(); QS.i++; drawQ(); window.scrollTo(0, 0); };
  A.stop = finishQuiz;
}
function finishQuiz() {
  stopTick();
  var Q = QS; if (!Q) return;
  if (Q.exam) Q.list.forEach(function (it) { record(it.q.id, it.pick === 0); });
  var n = Q.list.length, good = Q.list.filter(function (it) { return it.pick === 0; }).length, note = good / n * 20;
  if (Q.exam) { S.exams.push({ d: Date.now(), good: good, n: n }); S.exams = S.exams.slice(-12); save(); }
  var items = Q.exam ? Q.list : Q.list.filter(function (it) { return it.pick !== 0; });
  var msg = note >= 16 ? 'Très solide. Garde le rythme avec un cas pratique.' : note >= 12 ? 'C\'est bien parti. Reprends les questions ratées ci-dessous.' : note >= 8 ? 'La base est là. Relis les fiches des questions ratées, puis recommence.' : 'Repars des fiches et des cartes avant de retenter : ça va venir.';
  QS = null;
  view.innerHTML = '<div class="narrow stack">' +
    '<div><p class="eyebrow">' + (Q.exam ? 'Examen blanc terminé' : 'Série terminée') + '</p><div class="score"><span class="big">' + fmt(note, 1) + '</span><span class="muted">/ 20 · ' + good + ' bonne' + (good > 1 ? 's' : '') + ' réponse' + (good > 1 ? 's' : '') + ' sur ' + n + '</span></div><p class="lead">' + msg + '</p></div>' +
    '<div class="row"><button class="btn" data-act="again">Recommencer</button><a class="btn ghost" href="#qcm">Retour aux QCM</a></div>' +
    (items.length ? '<div><h2 class="h2">' + (Q.exam ? 'Correction' : 'À revoir') + '</h2><ul class="review">' + items.map(function (it) {
      var ok = it.pick === 0;
      return '<li class="' + (ok ? 'ok' : '') + '"><div class="rq">' + esc(it.q.q) + '</div>' +
        (ok ? '' : '<div class="ra">Ta réponse : ' + (it.pick === null ? 'aucune' : esc(it.q.opts[it.pick])) + '</div>') +
        '<div>Bonne réponse : <b>' + esc(it.q.opts[0]) + '</b></div><div class="ra">' + esc(it.q.e) + ' <a href="#fiche-' + it.q.s + '">Fiche ' + it.q.s + '</a></div></li>';
    }).join('') + '</ul></div>' : '<p>Aucune erreur sur cette série.</p>') + '</div>';
  A.again = function () { startQuiz(Q.mode, Q.arg); window.scrollTo(0, 0); };
  window.scrollTo(0, 0);
}

/* ───────── entraînements ───────── */
var DR = null;
function viewDrills() {
  setTab('entrainement');
  DR = { tab: (DR && DR.tab) || 'intentions' };
  openDrill(DR.tab);
}
function drillShell(inner) {
  var keys = Object.keys(D.drills);
  var chips = keys.map(function (k) { return '<button class="chip' + (DR.tab === k ? ' on' : '') + '" data-act="tab" data-k="' + k + '">' + D.drills[k].name + '</button>'; }).join('') +
    '<button class="chip' + (DR.tab === 'calc' ? ' on' : '') + '" data-act="tab" data-k="calc">Calculs (budget, ROAS, ROI)</button>' +
    '<button class="chip' + (DR.tab === 'code' ? ' on' : '') + '" data-act="tab" data-k="code">Trouve les erreurs</button>';
  view.innerHTML = '<div class="narrow"><h1 class="page-h">Entraînements</h1><p class="lead">Des séries courtes pour automatiser les réflexes du QCM et du cas pratique.</p><div class="row" style="margin:16px 0 20px">' + chips + '</div>' + inner + '</div>';
  A.tab = function (b) { openDrill(b.dataset.k); };
}
function openDrill(k) {
  DR = { tab: k };
  if (k === 'calc') { DR.ok = 0; DR.n = 0; newCalc(); }
  else if (k === 'code') { DR.sel = {}; DR.done = false; drawCode(); }
  else { DR.items = shuffle(D.drills[k].items); DR.i = 0; DR.ok = 0; DR.pick = null; drawClass(); }
}
function drawClass() {
  var ds = D.drills[DR.tab], n = DR.items.length;
  if (DR.i >= n) {
    var pct = Math.round(100 * DR.ok / n);
    if (!(S.drills[DR.tab] >= pct)) { S.drills[DR.tab] = pct; save(); }
    drillShell('<div class="panel stack"><div class="score"><span class="big">' + DR.ok + ' / ' + n + '</span><span class="muted">' + (pct === 100 ? 'Sans faute.' : pct >= 75 ? 'Presque parfait.' : 'Encore un tour et ça rentre.') + ' Meilleur score : ' + S.drills[DR.tab] + ' %</span></div><div class="row"><button class="btn" data-act="tab" data-k="' + DR.tab + '">Rejouer</button></div></div>');
    return;
  }
  var it = DR.items[DR.i], done = DR.pick !== null;
  drillShell('<p class="eyebrow" style="margin-bottom:8px">' + ds.ask + ' · ' + (DR.i + 1) + ' / ' + n + '</p>' +
    '<div class="prompt' + (ds.mono ? ' mono' : '') + '">' + esc(it[0]) + '</div>' +
    '<div class="classes">' + ds.classes.map(function (c, i) {
      var cls = 'opt'; if (done) { if (i === it[1]) cls += ' good'; else if (i === DR.pick) cls += ' bad'; }
      return '<button class="' + cls + '" data-act="cls" data-i="' + i + '"' + (done ? ' disabled' : '') + '>' + esc(c) + '</button>';
    }).join('') + '</div>' +
    (done ? '<div class="row" style="margin-top:16px;justify-content:space-between"><span role="status"><b>' + (DR.pick === it[1] ? 'Oui.' : 'Non : ' + esc(ds.classes[it[1]]) + '.') + '</b></span><button class="btn" id="nextBtn" data-act="nx">Suivant</button></div>' : ''));
  A.cls = function (b) { if (DR.pick !== null) return; DR.pick = +b.dataset.i; if (DR.pick === it[1]) DR.ok++; drawClass(); var nb = $('#nextBtn'); if (nb) nb.focus(); };
  A.nx = function () { DR.i++; DR.pick = null; drawClass(); };
}

/* calculs */
var GENS = [
  function () { var imp = pick([2000, 5000, 8000, 12000, 20000]), ctr = pick([1.5, 2, 2.5, 4, 5, 6]), cl = Math.round(imp * ctr / 100);
    return { q: 'Une annonce reçoit ' + fmt(imp) + ' impressions et ' + fmt(cl) + ' clics. Quel est son CTR ?', a: cl / imp * 100, u: '%', sol: 'CTR = clics ÷ impressions = ' + fmt(cl) + ' ÷ ' + fmt(imp) + ' = ' + fmt(cl / imp * 100, 1) + ' %. Le CTR mesure l\'attractivité de l\'annonce.' }; },
  function () { var cl = pick([400, 800, 1500, 2000, 2500]), cpc = pick([0.35, 0.5, 0.6, 0.8, 1.2]), cout = cl * cpc;
    return { q: 'Une campagne a coûté ' + fmt(cout) + ' € pour ' + fmt(cl) + ' clics. Quel est le CPC moyen ?', a: cpc, u: '€', sol: 'CPC = coût ÷ clics = ' + fmt(cout) + ' ÷ ' + fmt(cl) + ' = ' + fmt(cpc, 2) + ' €. C\'est le prix du trafic.' }; },
  function () { var cl = pick([1000, 2000, 4000, 6000]), t = pick([1, 1.5, 2, 3, 5]), cv = cl * t / 100;
    return { q: fmt(cl) + ' clics ont généré ' + fmt(cv) + ' conversions. Quel est le taux de conversion ?', a: t, u: '%', sol: 'Taux de conversion = conversions ÷ clics = ' + fmt(cv) + ' ÷ ' + fmt(cl) + ' = ' + fmt(t, 1) + ' %. Il diagnostique la landing et l\'offre.' }; },
  function () { var cout = pick([600, 900, 1200, 2400]), cv = pick([20, 30, 40, 60]);
    return { q: 'Dépense : ' + fmt(cout) + ' €. Conversions : ' + cv + '. Quel est le CPA ?', a: cout / cv, u: '€', sol: 'CPA = coût ÷ conversions = ' + fmt(cout) + ' ÷ ' + cv + ' = ' + fmt(cout / cv, 2) + ' €. C\'est le prix d\'un client.' }; },
  function () { var dep = pick([800, 1200, 1500, 2000]), r = pick([2, 2.5, 3, 4, 5]), ca = dep * r;
    return { q: 'Dépense : ' + fmt(dep) + ' €. Chiffre d\'affaires généré : ' + fmt(ca) + ' €. Quel est le ROAS ?', a: r, u: '', sol: 'ROAS = CA ÷ dépense = ' + fmt(ca) + ' ÷ ' + fmt(dep) + ' = ' + fmt(r, 1) + '. Chaque euro investi rapporte ' + fmt(r, 1) + ' € de chiffre d\'affaires.' }; },
  function () { var v = pick([30, 45, 60, 90]), t = pick([1, 1.5, 2, 3]), cl = v / (t / 100);
    return { q: 'Objectif : ' + v + ' ventes par mois. Taux de conversion : ' + fmt(t, 1) + ' %. Combien de clics faut-il ?', a: cl, u: 'clics', sol: 'On remonte la chaîne : ventes ÷ taux de conversion = ' + v + ' ÷ ' + fmt(t, 1) + ' % = ' + fmt(cl) + ' clics.' }; },
  function () { var v = pick([30, 45, 60, 90]), t = pick([1, 1.5, 2, 3]), cpc = pick([0.4, 0.5, 0.6, 0.8, 1]), cl = v / (t / 100), b = cl * cpc;
    return { q: 'Budget à rebours. Objectif : ' + v + ' ventes par mois, taux de conversion ' + fmt(t, 1) + ' %, CPC estimé ' + fmt(cpc, 2) + ' €. Quel budget mensuel prévoir ?', a: b, u: '€', sol: 'Clics = ' + v + ' ÷ ' + fmt(t, 1) + ' % = ' + fmt(cl) + '. Budget = ' + fmt(cl) + ' × ' + fmt(cpc, 2) + ' € = ' + fmt(b) + ' €. Pense à réserver 10 à 15 % aux tests.' }; },
  function () { var dep = pick([1000, 1200, 1500, 2000]), r = pick([2, 2.5, 3, 4]), m = pick([30, 40, 50, 60]), ca = dep * r, marge = ca * m / 100, roi = (marge - dep) / dep * 100;
    return { q: 'Dépense : ' + fmt(dep) + ' €. Chiffre d\'affaires : ' + fmt(ca) + ' €. Marge brute : ' + m + ' %. Quel est le ROI, en % ?', a: roi, u: '%', sol: 'Marge = ' + fmt(ca) + ' × ' + m + ' % = ' + fmt(marge) + ' €. Profit = ' + fmt(marge) + ' − ' + fmt(dep) + ' = ' + fmt(marge - dep) + ' €. ROI = ' + fmt(marge - dep) + ' ÷ ' + fmt(dep) + ' = ' + (roi > 0 ? '+' : '') + fmt(roi, 0) + ' %.' + (roi < 0 ? ' La campagne perd de l\'argent malgré un ROAS de ' + fmt(r, 1) + '.' : '') }; }
];
function newCalc() { DR.ex = pick(GENS)(); DR.res = null; drawCalc(); }
function drawCalc() {
  var ex = DR.ex, done = DR.res !== null;
  drillShell('<p class="eyebrow" style="margin-bottom:8px">Calculs · ' + DR.ok + ' juste' + (DR.ok > 1 ? 's' : '') + ' sur ' + DR.n + '</p>' +
    '<div class="panel"><p style="font-size:18px;font-weight:600">' + ex.q + '</p>' +
    '<form class="calc-in" data-sub="check"><label for="calc" class="small">Ta réponse' + (ex.u ? ' (' + ex.u + ')' : '') + '</label><input id="calc" type="text" inputmode="decimal" autocomplete="off"' + (done ? ' disabled value="' + esc(DR.typed) + '"' : '') + '>' +
    (done ? '' : '<button class="btn" type="submit">Valider</button>') + '</form>' +
    (done ? '<div class="fb ' + (DR.res ? 'good' : 'bad') + '" role="status"><b>' + (DR.res ? 'Juste' : 'Pas tout à fait') + '</b>' + ex.sol + '</div><div class="row" style="margin-top:14px"><button class="btn" id="nextBtn" data-act="more">Exercice suivant</button></div>' : '') +
    '</div><p class="note">Formules : CTR = clics ÷ impressions · CPC = coût ÷ clics · taux de conversion = conversions ÷ clics · CPA = coût ÷ conversions · ROAS = CA ÷ dépense · ROI = (marge − dépense) ÷ dépense.</p>');
  A.check = function () {
    var v = $('#calc').value; if (!v.trim()) return;
    var x = parseFloat(v.replace(/\s|€|%|\+/g, '').replace('−', '-').replace(',', '.')); if (isNaN(x)) return;
    DR.typed = v; DR.n++;
    DR.res = Math.abs(x - ex.a) <= Math.max(Math.abs(ex.a) * 0.02, 0.011);
    if (DR.res) DR.ok++;
    drawCalc(); var nb = $('#nextBtn'); if (nb) nb.focus();
  };
  A.more = function () { newCalc(); var c = $('#calc'); if (c) c.focus(); };
}

/* trouve les erreurs */
function drawCode() {
  var L = D.code.lines, done = DR.done;
  var nbErr = L.filter(function (l) { return l[1]; }).length;
  var found = L.filter(function (l, i) { return l[1] && DR.sel[i]; }).length;
  drillShell('<p class="eyebrow" style="margin-bottom:8px">Exercice vu en cours</p>' +
    '<p style="margin-bottom:12px">Au moins 6 problèmes SEO se cachent dans ce code. Touche les lignes fautives, puis vérifie.</p>' +
    '<div class="codebox">' + L.map(function (l, i) {
      var cls = ''; if (done) cls = l[1] ? (DR.sel[i] ? 'hit' : 'miss') : (DR.sel[i] ? 'wrongsel' : ''); else if (DR.sel[i]) cls = 'sel';
      return '<button class="' + cls + '" data-act="line" data-i="' + i + '"' + (done ? ' disabled' : '') + ' aria-pressed="' + (DR.sel[i] ? 'true' : 'false') + '">' + esc(l[0]) + '</button>';
    }).join('') + '</div>' +
    (done
      ? '<p style="margin:16px 0 10px" role="status"><b>' + found + ' erreur' + (found > 1 ? 's' : '') + ' trouvée' + (found > 1 ? 's' : '') + ' sur ' + nbErr + '.</b> En vert celles que tu as vues, en orange celles qui t\'ont échappé.</p>' +
        '<ul class="expl">' + L.filter(function (l) { return l[1]; }).map(function (l) { return '<li><code>' + esc(l[0].trim()) + '</code><br>' + esc(l[2]) + '</li>'; }).join('') + '<li>' + esc(D.code.hidden) + '</li></ul>' +
        '<h2 class="h2" style="margin-top:22px">Bonus : la réécriture pour « isolation combles Montpellier »</h2><ul class="expl">' + D.code.fix.map(function (f) { return '<li><b>' + f[0] + ' :</b> ' + esc(f[1]) + '</li>'; }).join('') + '</ul>' +
        '<div class="row" style="margin-top:16px"><button class="btn ghost" data-act="tab" data-k="code">Recommencer</button></div>'
      : '<div class="row" style="margin-top:16px"><button class="btn" data-act="verify">Vérifier</button></div>'));
  A.line = function (b) { var i = +b.dataset.i; DR.sel[i] = !DR.sel[i]; drawCode(); };
  A.verify = function () { DR.done = true; drawCode(); };
}

/* ───────── cas pratique ───────── */
var FIELDS = [
  ['d', '1. Diagnostic SEO', 'Ce qui ne va pas, chiffres du cas à l\'appui, comparés aux repères du cours (seuils, bonnes pratiques).'],
  ['r', '2. Trois recommandations prioritaires', 'Classées par impact et effort. Pour chacune : l\'action, puis l\'indicateur qui prouvera que ça marche.'],
  ['a', '3. Proposition de campagne Google Ads', 'Objectif, budget à rebours (montre le calcul), structure, mots-clés et négatifs, enchères, KPIs.']
];
var METHOD = '<div class="method" aria-label="Méthode attendue"><span>constat</span>→<span>donnée</span>→<span>recommandation</span>→<span>indicateur de succès</span></div>';
function viewCases() {
  setTab('cas');
  view.innerHTML = '<h1 class="page-h">Cas pratique</h1><p class="lead">Le cas de spécialisation compte pour la moitié de la note : une épreuve écrite individuelle d\'environ 1 heure, sur un cas d\'entreprise imposé. On attend un diagnostic SEO, 3 recommandations prioritaires et une proposition de campagne Google Ads (structure, mots-clés, KPIs, budget).</p>' +
    '<div class="panel" style="margin:20px 0"><h2 class="h2">La méthode qui rapporte des points</h2>' + METHOD + '<p class="note">Exemple : « Le LCP mobile est de 4,8 s (constat + donnée), au-dessus du seuil de 2,5 s. Je recommande de compresser les images (recommandation). On suivra le LCP dans PageSpeed (indicateur). »</p></div>' +
    '<div class="cases">' + D.cases.map(function (c) {
      var st = S.cas[c.id], started = st && (st.d || st.r || st.a);
      return '<a class="case-card" href="#cas-' + c.id + '"><span class="eyebrow">Cas ' + c.id + ' · ' + c.tag + '</span><h3>' + c.name + '</h3><p>' + c.pitch + '</p><span class="small">' + (started ? 'Reprendre ma copie' : 'Commencer') + ' →</span></a>';
    }).join('') + '</div>';
}
function viewCase(id) {
  var c = D.cases.filter(function (x) { return x.id === id; })[0]; if (!c) return viewCases();
  setTab('cas');
  var st = S.cas[id] || (S.cas[id] = {}), gr = S.grid[id] || (S.grid[id] = {});
  var T = { left: 60 * 60000, running: false, endAt: 0 };
  function gridScore() { return c.grid.filter(function (g, i) { return gr[i]; }).length * 2; }
  view.innerHTML = '<div class="fiche stack" style="gap:22px">' +
    '<div><a class="back" href="#cas">← Tous les cas</a><p class="eyebrow">Cas ' + c.id + ' · ' + c.tag + '</p><h1>' + c.name + '</h1><p class="lead">' + c.pitch + '</p></div>' +
    '<div class="panel brief"><h2 class="h2" style="margin-bottom:0">Les données du cas</h2><dl>' + c.data.map(function (d) { return '<dt>' + d[0] + '</dt><dd>' + d[1] + '</dd>'; }).join('') + '</dl></div>' +
    '<div class="row" style="justify-content:space-between"><div>' + METHOD + '</div><div class="row"><span class="timer" id="timer">60:00</span><button class="btn ghost" data-act="timer" id="timerBtn">Lancer le chrono (1 h)</button></div></div>' +
    FIELDS.map(function (f) {
      return '<div class="field"><label for="f-' + f[0] + '">' + f[1] + '<span class="hint"> · ' + f[2] + '</span></label><textarea id="f-' + f[0] + '" data-inp="txt" data-f="' + f[0] + '"></textarea></div>';
    }).join('') +
    '<div class="row"><button class="btn" data-act="sol">Voir le corrigé type</button><span class="ai-only"><button class="btn ghost" data-act="grade" id="gradeBtn">Faire corriger ma copie par Claude</button></span></div>' +
    '<div class="ai-out" id="gradeOut" hidden></div>' +
    '<div id="sol" hidden class="stack" style="gap:22px">' +
      '<div class="panel sol"><h2 class="h2">Corrigé type</h2>' +
        '<h3>Diagnostic SEO</h3><ul>' + c.sol.diag.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul>' +
        '<h3>Trois recommandations prioritaires</h3><ol>' + c.sol.recos.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ol>' +
        '<h3>Campagne Google Ads</h3><ul>' + c.sol.ads.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ul></div>' +
      '<div class="panel"><h2 class="h2">Note-toi honnêtement</h2><p class="muted small" style="margin-bottom:8px">Coche ce qui figure vraiment dans ta copie. Chaque ligne vaut 2 points.</p>' +
        '<ul class="check">' + c.grid.map(function (g, i) { return '<li><label><input type="checkbox" data-chg="grid" data-i="' + i + '"' + (gr[i] ? ' checked' : '') + '><span>' + g + '</span></label></li>'; }).join('') + '</ul>' +
        '<div class="score" style="margin-top:12px"><span class="big" id="gscore">' + gridScore() + '</span><span class="muted">/ 20</span></div></div>' +
    '</div></div>';
  FIELDS.forEach(function (f) { $('#f-' + f[0]).value = st[f[0]] || ''; });
  C.txt = function (el) { st[el.dataset.f] = el.value; save(); };
  C.grid = function (el) { gr[+el.dataset.i] = el.checked; save(); $('#gscore').textContent = gridScore(); };
  A.sol = function (b) { var s = $('#sol'); s.hidden = !s.hidden; b.textContent = s.hidden ? 'Voir le corrigé type' : 'Masquer le corrigé'; if (!s.hidden) s.scrollIntoView({ block: 'start' }); };
  A.timer = function (b) {
    if (T.running) { T.left = Math.max(0, T.endAt - Date.now()); T.running = false; stopTick(); b.textContent = 'Reprendre'; return; }
    if (T.left <= 0) T.left = 60 * 60000;
    T.running = true; T.endAt = Date.now() + T.left; b.textContent = 'Pause';
    tick = setInterval(function () {
      var el = $('#timer'); if (!el) return stopTick();
      var left = T.endAt - Date.now();
      el.textContent = clock(left); el.classList.toggle('low', left < 10 * 60000);
      if (left <= 0) { stopTick(); T.running = false; T.left = 0; el.textContent = 'Temps écoulé'; b.textContent = 'Relancer'; }
    }, 500);
  };
  A.grade = function (b) {
    var out = $('#gradeOut');
    if (!((st.d || '') + (st.r || '') + (st.a || '')).trim()) { out.hidden = false; out.textContent = 'Écris d\'abord ta copie dans les trois zones ci-dessus.'; return; }
    var prompt = "Tu corriges la copie d'un étudiant d'école de commerce (PGE 4) qui s'entraîne à une épreuve écrite individuelle d'environ 1 h : un « cas de spécialisation » SEO/SEA.\n" +
      "Attendus de l'épreuve : diagnostic SEO, 3 recommandations prioritaires, proposition de campagne Google Ads (structure, mots-clés, KPIs, budget). Méthode attendue : constat → donnée → recommandation → indicateur de succès.\n" +
      "Repères du cours : Core Web Vitals LCP ≤ 2,5 s, INP ≤ 200 ms, CLS ≤ 0,1 ; title 55-60 caractères, meta description 150-160 ; robots.txt bloque l'exploration, noindex désindexe ; 301 définitif, 302 temporaire ; un mot-clé = une intention = une page ; budget à rebours (ventes ÷ taux de conversion = clics ; clics × CPC = budget ; 10 à 15 % pour les tests) ; CTR = clics ÷ impressions, CPA = coût ÷ conversions, ROAS = CA ÷ dépense, ROI = (marge − dépense) ÷ dépense ; correspondances exacte, expression, large + mots-clés négatifs ; stratégies d'enchères : maximiser les clics, CPC manuel, maximiser les conversions, CPA cible, ROAS cible ; pas d'enchères intelligentes sans conversions trackées.\n\n" +
      "CAS : " + c.name + " (" + c.tag + "). " + c.pitch + "\nDONNÉES :\n" + c.data.map(function (d) { return '- ' + d[0] + ' : ' + d[1]; }).join('\n') +
      "\n\nCORRIGÉ TYPE (référence, d'autres bonnes réponses sont possibles) :\nDiagnostic : " + c.sol.diag.map(strip).join(' ') + "\nRecommandations : " + c.sol.recos.map(strip).join(' ') + "\nCampagne : " + c.sol.ads.map(strip).join(' ') +
      "\n\nCOPIE DE L'ÉTUDIANT :\n1. Diagnostic SEO :\n" + (st.d || '(vide)') + "\n\n2. Recommandations :\n" + (st.r || '(vide)') + "\n\n3. Campagne Google Ads :\n" + (st.a || '(vide)') +
      "\n\nRéponds en français, en tutoyant l'étudiant, en texte brut sans markdown ni astérisques, avec exactement ces rubriques en majuscules :\nNOTE ESTIMÉE : x/20 (diagnostic x/6, recommandations x/6, campagne x/6, méthode x/2)\nCE QUI EST BIEN : 2 ou 3 points\nCE QUI MANQUE : 3 à 5 points précis, en citant les données du cas à exploiter\nERREURS : calculs ou notions fausses, ou « aucune »\nPOUR GAGNER DES POINTS : une de ses recommandations réécrite au format constat → donnée → recommandation → indicateur\nSois exigeant mais encourageant. N'invente aucune donnée absente du cas. 300 mots maximum.";
    runAI(prompt, out, b);
  };
}

/* ───────── mes évaluations ───────── */
function viewEval() {
  setTab('evaluations');
  var nb = D.blocs.filter(function (b, i) { return S.blocs[i]; }).length;
  view.innerHTML = '<div class="stack" style="gap:30px">' +
    '<div><h1 class="page-h">Mes évaluations</h1><p class="lead">Trois notes, toutes obtenues pendant le module. D\'après le support, tout se joue le troisième jour : écrit le matin (QCM puis cas), oraux de groupe l\'après-midi.</p></div>' +
    '<div class="notes">' +
      '<div class="notecard main"><span class="pct">50 %</span><h3>Cas de spécialisation</h3><p>Écrit individuel sur table, environ 1 h. Un cas d\'entreprise imposé : diagnostic SEO, 3 recommandations prioritaires, proposition de campagne Google Ads (structure, mots-clés, KPIs, budget).</p><span class="tag">Évaluation finale · individuel</span></div>' +
      '<div class="notecard"><span class="pct">25 %</span><h3>QCM individuel</h3><p>Écrit sur table, environ 30 min. Les notions clés des 5 parties : moteurs, mots-clés, technique, Google Ads, KPIs, stratégies avancées.</p><span class="tag">Contrôle continu · individuel</span></div>' +
      '<div class="notecard"><span class="pct">25 %</span><h3>Étude de cas en groupe</h3><p>L\'oral : la stratégie SEO + SEA de votre entreprise, construite pendant les TD. 15 min de présentation, 5 min de questions.</p><span class="tag">Contrôle continu · groupe</span></div>' +
    '</div>' +

    '<section class="panel"><h2 class="h2">Le cas écrit (50 %) : quoi faire</h2>' + METHOD +
      '<ol style="margin-top:14px"><li><b>Lis le cas stylo en main</b> (5 min) : entoure chaque chiffre. Chacun est là pour être utilisé.</li>' +
      '<li><b>Diagnostic SEO</b> (15 min) : passe les 3 piliers en revue (technique, contenu, popularité) et compare chaque donnée à un repère du cours : LCP 2,5 s, INP 200 ms, CLS 0,1, title 55-60, pages indexées, intention.</li>' +
      '<li><b>3 recommandations prioritaires</b> (15 min) : pas dix. Classe-les par impact et effort, et termine chacune par son indicateur de succès.</li>' +
      '<li><b>Campagne Google Ads</b> (20 min) : objectif SMART, budget à rebours avec le calcul écrit, structure campagne > groupes, mots-clés avec correspondances et négatifs, stratégie d\'enchères justifiée, tracking, KPIs.</li>' +
      '<li><b>Relis tes calculs</b> (5 min) : ventes ÷ taux de conversion = clics ; clics × CPC = budget ; CA ÷ dépense = ROAS.</li></ol>' +
      '<p class="note">Ce que le correcteur veut voir : pas d\'opinion sans preuve. Une phrase comme « le site est lent » ne rapporte rien ; « LCP à 4,8 s, soit presque le double du seuil de 2,5 s » rapporte des points.</p>' +
      '<div class="row" style="margin-top:14px"><a class="btn" href="#cas">S\'entraîner sur un cas</a><a class="btn ghost" href="#entrainement">Réviser les calculs</a></div></section>' +

    '<section class="panel"><h2 class="h2">Le QCM (25 %) : quoi faire</h2>' +
      '<ul><li>Apprends par cœur les <b>chiffres</b> : 2,5 s / 200 ms / 0,1 · 55-60 et 150-160 caractères · 15 titres de 30 et 4 descriptions de 90 · 3 clics · 500 URL · 10 à 15 % de tests · 22 juillet 2026.</li>' +
      '<li>Connais les <b>formules</b> des 6 KPIs et l\'exemple chiffré du cours (1 200 €, 2 000 clics, 40 ventes, ROAS 2,7, ROI +33 %).</li>' +
      '<li>Méfie-toi des <b>pièges classiques</b> : robots.txt ≠ noindex, 301 ≠ 302, meta description ≠ critère de classement, Panda (contenu) ≠ Penguin (liens), ROAS ≠ ROI.</li>' +
      '<li>Le « Kahoot final » de 20 questions, juste avant l\'écrit, sert de révision : écoute bien les corrections.</li></ul>' +
      '<div class="row" style="margin-top:14px"><a class="btn" href="#qcm">Faire un examen blanc</a><a class="btn ghost" href="#cartes">Réviser les cartes</a></div></section>' +

    '<section class="panel"><h2 class="h2">L\'oral de groupe (25 %) : quoi faire</h2>' +
      '<p>Problématique : <b>comment votre entreprise peut-elle combiner SEO et SEA pour gagner en visibilité et atteindre un objectif marketing mesurable ?</b> Vous défendez votre stratégie comme devant un comité de direction.</p>' +
      '<ul style="margin-top:10px"><li>Groupes de 3 à 4, sur l\'entreprise d\'alternance d\'un membre (ou une entreprise validée par l\'intervenant).</li><li>15 min de présentation + 5 min de questions. <b>Tous les membres prennent la parole.</b> Ordre de passage tiré au sort.</li><li>Support de 12 à 15 slides : les 12 blocs ci-dessous.</li><li>La classe joue le comité de direction et challenge : « combien, pour quel résultat, comment on mesure ? ». Prépare ces trois réponses pour chaque action.</li><li>Chaque constat s\'appuie sur une donnée ou une capture d\'outil.</li></ul>' +
      '<div class="scroll" style="margin-top:16px"><table class="tbl"><tr><th>Critère</th><th>Ce qui est attendu</th><th>Points</th></tr>' +
        '<tr><td>Diagnostic SEO</td><td>Constats étayés par des données et des captures d\'outils</td><td class="num">/ 4</td></tr>' +
        '<tr><td>Stratégie SEO</td><td>Intentions respectées, actions priorisées par impact et effort</td><td class="num">/ 4</td></tr>' +
        '<tr><td>Campagne Google Ads</td><td>Structure lisible, annonces pertinentes, enchères justifiées</td><td class="num">/ 4</td></tr>' +
        '<tr><td>Pilotage</td><td>Budget à rebours, KPIs, tableau de bord, plan de test</td><td class="num">/ 4</td></tr>' +
        '<tr><td>Oral</td><td>Clarté, respect du temps, posture, cohérence SEO × SEA</td><td class="num">/ 4</td></tr></table></div>' +
      '<p class="note">Ce qui fait la différence : un fil conducteur clair entre le diagnostic, la stratégie et les chiffres. Vos mots-clés payants et votre plan SEO doivent raconter la même stratégie.</p>' +
      '<h3 style="font-size:17px;margin:20px 0 6px">Les 12 blocs du support · <span id="nbBlocs">' + nb + '</span> / 12 prêts</h3>' +
      '<ul class="check">' + D.blocs.map(function (b, i) {
        return '<li><label><input type="checkbox" data-chg="bloc" data-i="' + i + '"' + (S.blocs[i] ? ' checked' : '') + '><span>' + (i + 1) + '. ' + b[0] + (i < 6 ? ' <span class="muted small">(SEO)</span>' : ' <span class="muted small">(SEA)</span>') + '<small>' + b[1] + '</small></span></label></li>';
      }).join('') + '</ul></section>' +

    '<section class="panel"><h2 class="h2">Ton plan de révision</h2><div class="stack" style="gap:8px;margin-bottom:8px">' + examPanel() + '</div>' +
      '<ul class="plan">' +
        '<li><b>J-5</b><span>Lis les fiches 1 à 4 (SEO), puis fais les cartes de ces séquences.</span></li>' +
        '<li><b>J-4</b><span>Lis les fiches 5 à 7 (Google Ads, pilotage, stratégies avancées), puis leurs cartes.</span></li>' +
        '<li><b>J-3</b><span>QCM séquence par séquence. Termine par « Mes erreurs ».</span></li>' +
        '<li><b>J-2</b><span>Entraînements (intentions, enchères, calculs), puis un cas pratique chronométré.</span></li>' +
        '<li><b>J-1</b><span>Examen blanc, cartes « à revoir », relecture des « À retenir » et répétition de ta partie d\'oral.</span></li>' +
      '</ul></section>' +

    '<section class="panel"><h2 class="h2">À vérifier auprès de l\'intervenant</h2><p class="muted" style="margin-bottom:8px">Le support ne le précise pas :</p>' +
      '<ul><li>La date exacte pour ton groupe (le support indique le 2 novembre pour la troisième journée).</li><li>Les documents autorisés pendant l\'écrit, et la calculatrice.</li><li>Le barème du QCM : nombre de questions, points négatifs ou non.</li><li>La durée exacte de chaque partie (le support donne « environ 30 min » et « environ 1 h »).</li></ul></section>' +

    '<section class="panel"><h2 class="h2">Les 5 idées à emporter</h2><ol>' + D.ideas.map(function (x) { return '<li>' + x + '</li>'; }).join('') + '</ol></section>' +
    '</div>';
  C.date = function (el) { S.examDate = el.value; save(); viewEval(); };
  C.bloc = function (el) { S.blocs[+el.dataset.i] = el.checked; save(); $('#nbBlocs').textContent = D.blocs.filter(function (b, i) { return S.blocs[i]; }).length; };
}

/* ───────── questions annoncées pour le contrôle ───────── */
var SURE = CARDS.filter(function (c) { return c.sure; });
function viewSure() {
  setTab('tout');
  view.innerHTML = '<article class="fiche"><a class="back" href="#tout">← Tous les résultats</a>' +
    '<p class="eyebrow">Annoncé pour le contrôle</p><h1>' + SURE.length + ' questions à savoir par cœur</h1>' +
    '<p class="lead">Chaque réponse est rédigée comme tu peux l\'écrire sur ta copie : la réponse directe d\'abord, puis le détail et un exemple. Cache la réponse, récite-la, puis vérifie.</p>' +
    '<div class="row" style="margin:18px 0 6px"><a class="btn" href="#cartes-controle">M\'entraîner en cartes</a><button class="btn ghost" data-act="openAll">Tout afficher</button></div>' +
    SURE.map(function (c, i) {
      return '<details class="qa sure"><summary><span class="num">' + (i + 1) + '</span>' + c.q + '</summary><div class="ans">' + c.a +
        '<p class="small" style="margin-top:10px"><a href="#fiche-' + c.s + '">Revoir la fiche ' + c.s + '</a></p></div></details>';
    }).join('') + '</article>';
  A.openAll = function (b) {
    var open = b.textContent === 'Tout afficher';
    $$('details.sure').forEach(function (d) { d.open = open; });
    b.textContent = open ? 'Tout masquer' : 'Tout afficher';
  };
}

/* ───────── menu « Plus » (barre du bas sur téléphone) ───────── */
function viewPlus() {
  setTab('plus');
  var item = function (href, t, d) { return '<a class="mode" href="' + href + '" style="text-decoration:none;color:inherit"><h3>' + t + '</h3><p>' + d + '</p></a>'; };
  view.innerHTML = '<h1 class="page-h">Plus</h1><div class="modes" style="margin-top:18px">' +
    item('#entrainement', 'Entraînements', 'Classer des requêtes, calculer CPC, CPA, ROAS et ROI, trouver les erreurs dans un code.') +
    item('#cas', 'Cas pratique', "Trois cas corrigés pour préparer l'écrit individuel, qui compte pour 50 % de la note.") +
    item('#evaluations', 'Mes évaluations', "Les trois épreuves, ce qu'on attend de toi et le plan de révision.") +
    '</div>';
}

/* ───────── clavier ───────── */
document.addEventListener('keydown', function (e) {
  if (e.metaKey || e.ctrlKey || e.altKey) return;
  var t = e.target, typing = t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable);
  if (typing) return;
  if (cur === 'cartes' && CS && CS.i < CS.list.length) {
    if (!CS.shown && (e.key === ' ' || e.key === 'Enter')) { e.preventDefault(); A.reveal && A.reveal(); }
    else if (CS.shown && (e.key === '1' || e.key === '2' || e.key === '3')) { A.rate && A.rate({ dataset: { r: String(+e.key - 1) } }); }
  } else if (cur === 'lexique' && LC && LC.i < LC.list.length) {
    if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); A.flip && A.flip(); }
    else if (LC.on && (e.key === '1' || e.key === '2' || e.key === '3')) { A.lrate && A.lrate({ dataset: { r: String(+e.key - 1) } }); }
  } else if (cur === 'qcm' && QS) {
    var k = 'abcd'.indexOf(e.key.toLowerCase()); if (k < 0) k = '1234'.indexOf(e.key);
    if (k >= 0 && A.pick) A.pick({ dataset: { k: String(k) } });
  }
});

route();
})();
