/* Galzin — Bûchettes de Noël : kit d'éléments fond vert (1080×1920).
   Chaque élément = GZ.E.<nom>(root, tl, t0, options) : ajoute son DOM dans root et ses animations
   dans la timeline GSAP à partir de t0. Tout est déterministe (aléatoire à graine fixe).
   Règle fond vert : formes pleines, contours nets, aucune ombre floue ni transparence sur le vert. */
(function () {
  const C = {
    choc: "#5C2E15", fonce: "#3B1F0E", creme: "#FDF0E2", sable: "#EEDDC5", caramel: "#C58243",
    cu1: "#8A4A1C", cu2: "#D89D58", cu3: "#F1C680", orange: "#E8721D", rouge: "#E30F20", blanc: "#FFFFFF",
  };
  const TAU = Math.PI * 2;
  // window.GZ_ASSETS = chemin du dossier assets/ vu depuis la page ("assets/" ou "../assets/").
  const LOGO = (window.GZ_ASSETS || "assets/") + "img/galzin-logo.png";
  let uid = 0;

  function rng(seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function add(root, html, cls) {
    const d = document.createElement("div");
    d.className = "el" + (cls ? " " + cls : "");
    d.innerHTML = html;
    root.appendChild(d);
    return d;
  }
  // Affiche l'élément à t0, le masque à t1 (si fourni).
  function windowed(tl, el, t0, t1) {
    if (t0 > 0.001) {
      gsap.set(el, { autoAlpha: 0 });
      tl.set(el, { autoAlpha: 1 }, t0);
    }
    if (t1 != null) tl.set(el, { autoAlpha: 0 }, t1);
  }
  function fit(el, maxW, minPx) {
    let fs = parseFloat(getComputedStyle(el).fontSize);
    let guard = 0;
    while (el.scrollWidth > maxW && fs > (minPx || 20) && guard++ < 200) {
      fs -= 1;
      el.style.fontSize = fs + "px";
    }
  }
  function letters(el) {
    const txt = el.textContent;
    el.textContent = "";
    const out = [];
    for (const ch of txt) {
      const s = document.createElement("span");
      s.className = "ch";
      s.textContent = ch === " " ? " " : ch;
      el.appendChild(s);
      out.push(s);
    }
    return out;
  }

  /* ---------- formes ---------- */
  function fwave(x, ph) {
    return 0.66 * Math.sin((TAU * x) / 1080 + ph) + 0.34 * Math.sin((TAU * x) / 540 + 2 * ph + 1.1);
  }
  // Bande ondulée : side "top" = remplit au-dessus du bord, "bottom" = en dessous.
  function wavePath(side, y, amp, ph, x0, x1) {
    let d = "";
    for (let x = x0; x <= x1; x += 12) d += (d ? "L" : "M") + x + " " + (y + amp * fwave(x, ph)).toFixed(1);
    const far = side === "top" ? -900 : 2900;
    return d + "L" + x1 + " " + far + "L" + x0 + " " + far + "Z";
  }
  function star4(size, fill, stroke, sw) {
    return (
      '<svg class="st" width="' + size + '" height="' + size + '" viewBox="-20 -20 40 40" style="overflow:visible">' +
      '<path d="M0 -18 L4.4 -4.4 L18 0 L4.4 4.4 L0 18 L-4.4 4.4 L-18 0 L-4.4 -4.4 Z" fill="' + fill + '"' +
      (stroke ? ' stroke="' + stroke + '" stroke-width="' + (sw || 2) + '" stroke-linejoin="round"' : "") + "/></svg>"
    );
  }
  function tirets(cote, color, k) {
    const sg = cote === "g" ? -1 : 1;
    const w = 130 * k, h = 110 * k;
    const cx = cote === "g" ? w - 8 * k : 8 * k, cy = h / 2;
    return (
      '<svg class="tirets" width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + " " + h + '" style="overflow:visible">' +
      '<g fill="none" stroke="' + color + '" stroke-width="' + 16 * k + '" stroke-linecap="round">' +
      '<path d="M' + cx + " " + (cy - 40 * k) + "l" + sg * 90 * k + " " + -40 * k + '"/>' +
      '<path d="M' + cx + " " + cy + "l" + sg * 120 * k + ' 0"/>' +
      '<path d="M' + cx + " " + (cy + 40 * k) + "l" + sg * 90 * k + " " + 40 * k + '"/></g></svg>'
    );
  }
  function sealPath(R, bumps, depth) {
    let d = "";
    const n = bumps * 16;
    for (let i = 0; i <= n; i++) {
      const a = (i / n) * TAU;
      const r = R - depth / 2 + (depth / 2) * Math.cos(bumps * a);
      d += (i ? "L" : "M") + (r * Math.cos(a)).toFixed(1) + " " + (r * Math.sin(a)).toFixed(1);
    }
    return d + "Z";
  }
  function sealSVG(R, bumps) {
    const id = "gz" + ++uid;
    const S = 2 * R + 40;
    return (
      '<svg class="seal" width="' + S + '" height="' + S + '" viewBox="' + -S / 2 + " " + -S / 2 + " " + S + " " + S + '">' +
      '<defs><radialGradient id="' + id + '" cx="38%" cy="30%" r="80%"><stop offset="0" stop-color="' + C.orange + '"/>' +
      '<stop offset="1" stop-color="' + C.rouge + '"/></radialGradient></defs>' +
      '<path d="' + sealPath(R, bumps || 18, R * 0.11) + '" fill="url(#' + id + ')" stroke="' + C.fonce + '" stroke-width="' +
      Math.max(6, R * 0.035) + '" stroke-linejoin="round"/>' +
      '<circle r="' + R * 0.8 + '" fill="none" stroke="' + C.creme + '" stroke-width="' + Math.max(4, R * 0.022) +
      '" stroke-dasharray="' + R * 0.085 + " " + R * 0.06 + '"/></svg>'
    );
  }

  /* ---------- petits effets réutilisables ---------- */
  // Gerbe d'étoiles dorées qui part du point (cx, cy).
  function burst(root, tl, t, cx, cy, n, r0, r1, seed, size) {
    const R = rng(seed || 7);
    const el = add(root, "", "burst");
    windowed(tl, el, t, t + 0.75);
    for (let i = 0; i < n; i++) {
      const a = (i / n) * TAU + R() * 0.5;
      const s = (size || 54) * (0.6 + R() * 0.7);
      const w = document.createElement("div");
      w.className = "abs";
      w.style.cssText = "left:" + (cx - s / 2) + "px;top:" + (cy - s / 2) + "px;width:" + s + "px;height:" + s + "px";
      w.innerHTML = star4(s, i % 3 === 1 ? C.creme : C.cu3, C.cu1, 2.2);
      el.appendChild(w);
      const d0 = r0 * (0.8 + R() * 0.4), d1 = r1 * (0.8 + R() * 0.4);
      tl.fromTo(w, { x: Math.cos(a) * d0, y: Math.sin(a) * d0, scale: 0, rotation: 0 },
        { x: Math.cos(a) * d1, y: Math.sin(a) * d1, scale: 1, rotation: 120, duration: 0.32, ease: "power3.out", immediateRender: false }, t);
      tl.to(w, { scale: 0, rotation: 200, duration: 0.3, ease: "power2.in" }, t + 0.36 + R() * 0.08);
    }
    return el;
  }
  // Étoiles fixes qui scintillent autour d'un élément (pos = [[x, y, taille], …]).
  function twinkles(parent, tl, t0, t1, pos, seed) {
    const R = rng(seed || 3);
    pos.forEach(function (p, i) {
      const w = document.createElement("div");
      w.className = "abs";
      w.style.cssText = "left:" + (p[0] - p[2] / 2) + "px;top:" + (p[1] - p[2] / 2) + "px;width:" + p[2] + "px;height:" + p[2] + "px";
      w.innerHTML = star4(p[2], i % 2 ? C.creme : C.cu3, C.cu1, 2.2);
      parent.appendChild(w);
      gsap.set(w, { scale: 0 });
      let t = t0 + R() * 0.5;
      while (t + 0.8 < t1) {
        tl.fromTo(w, { scale: 0, rotation: 0 }, { scale: 1, rotation: 90, duration: 0.36, ease: "back.out(2)", immediateRender: false }, t);
        tl.to(w, { scale: 0, rotation: 180, duration: 0.34, ease: "power2.in" }, t + 0.42);
        t += 1.05 + R() * 0.7;
      }
    });
  }

  /* ---------- badge « 3+1 OFFERT » ---------- */
  function badgeHTML(cx, cy, R, ruban) {
    const S = 2 * R + 40;
    let h =
      '<div class="abs bwrap" style="left:' + (cx - S / 2) + "px;top:" + (cy - S / 2) + "px;width:" + S + "px;height:" + S + 'px">' +
      '<svg class="abs bring" width="' + S + '" height="' + S + '" viewBox="' + -S / 2 + " " + -S / 2 + " " + S + " " + S +
      '" style="overflow:visible"><circle r="' + R * 0.9 + '" fill="none" stroke="' + C.creme + '" stroke-width="18"/></svg>' +
      '<div class="abs brot" style="left:0;top:0;width:' + S + "px;height:" + S + 'px">' + sealSVG(R) +
      '<div class="abs bseal-in" style="left:0;top:0;width:' + S + "px;height:" + S + 'px"></div></div>' +
      '<div class="abs btxt" style="left:0;top:0;width:' + S + "px;height:" + S + 'px">' +
      '<div class="b1" style="font-size:' + R * 0.98 + 'px">3+1</div>' +
      '<div class="b2" style="font-size:' + R * 0.4 + 'px">OFFERT</div></div></div>';
    if (ruban) {
      const rw = 760, rh = 104, ry = cy + R + 22;
      h +=
        '<div class="abs ruban" style="left:' + (540 - rw / 2) + "px;top:" + ry + "px;width:" + rw + "px;height:" + rh + 'px">' +
        '<svg class="abs" width="' + rw + '" height="' + rh + '" viewBox="0 0 ' + rw + " " + rh + '" style="left:0;top:0;overflow:visible">' +
        '<path d="M4 4H' + (rw - 4) + "L" + (rw - 40) + " " + rh / 2 + "L" + (rw - 4) + " " + (rh - 4) + "H4L40 " + rh / 2 + 'Z" fill="' +
        C.choc + '" stroke="' + C.creme + '" stroke-width="7" stroke-linejoin="round"/></svg>' +
        '<div class="abs rtxt" style="left:0;top:0;width:' + rw + "px;height:" + rh + 'px">' + ruban + "</div></div>";
    }
    return h;
  }
  function badgeAnim(root, el, tl, t, dur, cx, cy, R, rot, opts) {
    const wrap = el.querySelector(".bwrap"), ring = el.querySelector(".bring circle"), seal = el.querySelector(".seal");
    const ruban = el.querySelector(".ruban");
    gsap.set(wrap, { scale: 0, rotation: rot - 40 });
    gsap.set(ring, { attr: { "stroke-width": 0 } });
    tl.to(wrap, { scale: 1.16, rotation: rot + 4, duration: 0.3, ease: "power3.out" }, t);
    tl.to(wrap, { scale: 1, rotation: rot, duration: 0.22, ease: "back.out(2.5)" }, t + 0.3);
    tl.fromTo(ring, { attr: { r: R * 0.7, "stroke-width": 26 } }, { attr: { r: R * 1.75, "stroke-width": 0 }, duration: 0.55, ease: "power2.out", immediateRender: false }, t + 0.18);
    burst(root, tl, t + 0.2, cx, cy, 10, R * 0.9, R * 1.75, 11, R * 0.34);
    const idle0 = t + 0.6, idle1 = t + dur - (opts && opts.exit ? 0.5 : 0);
    const n = Math.max(1, Math.floor((idle1 - idle0) / 0.55));
    tl.to(wrap, { scale: 1.06, duration: (idle1 - idle0) / (2 * n), ease: "sine.inOut", yoyo: true, repeat: 2 * n - 1 }, idle0);
    tl.fromTo(seal, { rotation: 0 }, { rotation: 18 * (dur - 0.5), duration: dur - 0.5, ease: "none", transformOrigin: "50% 50%" }, t + 0.5);
    if (ruban) {
      gsap.set(ruban, { scaleX: 0 });
      tl.to(ruban, { scaleX: 1, duration: 0.4, ease: "back.out(1.7)" }, t + 0.55);
      if (opts && opts.exit) tl.to(ruban, { scaleX: 0, duration: 0.25, ease: "power2.in" }, t + dur - 0.55);
    }
    if (opts && opts.exit) tl.to(wrap, { scale: 0, rotation: rot + 50, duration: 0.38, ease: "back.in(1.8)", overwrite: "auto" }, t + dur - 0.42);
  }

  /* ---------- bandeau vague du haut (titre) ---------- */
  function bandeauHaut(root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 5.5;
    const yb = o.y || 540;
    const el = add(root,
      '<div class="abs band" style="left:0;top:0;width:1080px;height:700px">' +
      '<svg class="abs wv" width="2600" height="1600" viewBox="-200 -900 2600 1600" style="left:-200px;top:-900px">' +
      '<path d="' + wavePath("top", yb + 34, 30, 0.9, -200, 2400) + '" fill="' + C.caramel + '"/>' +
      '<path d="' + wavePath("top", yb + 13, 30, 0.55, -200, 2400) + '" fill="' + C.sable + '"/>' +
      '<path d="' + wavePath("top", yb, 30, 0.3, -200, 2400) + '" fill="' + C.choc + '"/></svg>' +
      '<img class="abs logo" src="' + LOGO + '" alt="Galzin" style="left:60px;top:' + (o.final ? 206 : 198) + 'px;width:228px;height:228px"/>' +
      '<div class="abs t1" style="left:316px;top:' + (o.final ? 188 : 180) + 'px">LES BÛCHETTES</div>' +
      '<div class="abs t2" style="left:316px;top:' + (o.final ? 296 : 300) + 'px">' + tirets("g", C.cu3, 0.46) +
      '<span class="t2s">de Noël</span>' + (o.final ? "" : tirets("d", C.cu3, 0.46)) + "</div></div>");
    const band = el.querySelector(".band"), wv = el.querySelector(".wv"), logo = el.querySelector(".logo");
    const t1 = el.querySelector(".t1"), t2 = el.querySelector(".t2");
    fit(t1, 1080 - 316 - 100, 60);
    const chs = letters(t1);
    windowed(tl, el, t0, o.exit === false ? null : t0 + dur);
    tl.fromTo(band, { y: -760 }, { y: 0, duration: 0.7, ease: "back.out(1.15)", immediateRender: t0 <= 0.001 }, t0);
    tl.fromTo(wv, { x: 0 }, { x: -70 * dur, duration: dur, ease: "none", immediateRender: false }, t0);
    tl.fromTo(logo, { scale: 0, rotation: -40 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.9)" }, t0 + 0.38);
    tl.fromTo(chs, { y: 70, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "back.out(1.8)", stagger: 0.028 }, t0 + 0.5);
    tl.fromTo(t2, { scale: 0.4, opacity: 0, transformOrigin: "0% 50%" }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2)" }, t0 + 0.95);
    tl.to(logo, { rotation: 5, duration: 0.5, ease: "sine.inOut", yoyo: true, repeat: 1 }, t0 + 1.7);
    twinkles(band, tl, t0 + 1.2, t0 + dur - (o.exit === false ? 0 : 0.7), o.final ? [[1000, 150, 56], [300, 492, 44]] : [[1004, 150, 60], [960, 462, 48], [300, 492, 44]], 5);
    if (o.exit !== false) tl.to(band, { y: -780, duration: 0.5, ease: "back.in(1.1)" }, t0 + dur - 0.55);
    return el;
  }

  const E = {};

  /* 01 — Titre : bandeau vague chocolat en haut, logo + « LES BÛCHETTES de Noël » */
  E.titre = function (root, tl, t0, o) { return bandeauHaut(root, tl, t0, o); };

  /* 05 — Final haut : le même bandeau + badge « 3+1 OFFERT » (reste jusqu'à la fin) */
  E.finalHaut = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 5;
    bandeauHaut(root, tl, t0, { dur: dur, final: true, exit: false });
    const cx = 842, cy = 622, R = 170;
    const el = add(root, badgeHTML(cx, cy, R, null));
    windowed(tl, el, t0 + 0.9, null);
    badgeAnim(root, el, tl, t0 + 0.9, dur - 0.9, cx, cy, R, -8, { exit: false });
    return el;
  };

  /* 04 — Badge seul « 3+1 OFFERT » + ruban « SUR LES BÛCHETTES DE NOËL » */
  E.badge = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 5;
    const cx = 540, cy = o.cy || 360, R = o.R || 215;
    const el = add(root, badgeHTML(cx, cy, R, "SUR LES BÛCHETTES DE NOËL"));
    windowed(tl, el, t0, o.exit === false ? null : t0 + dur);
    badgeAnim(root, el, tl, t0, dur, cx, cy, R, -7, { exit: o.exit !== false });
    return el;
  };

  /* 02 — Accroche « Laquelle est pour toi ? » + flèche vers la bûchette */
  E.laquelle = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 3.5;
    const el = add(root,
      '<svg class="abs" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">' +
      '<g class="fl" fill="none" stroke-linecap="round" stroke-linejoin="round">' +
      '<path class="fo" pathLength="1" d="M236 1372 C150 1300 190 1196 322 1178" stroke="' + C.fonce + '" stroke-width="34"/>' +
      '<path class="fo2" d="M268 1136 L330 1177 L282 1232" stroke="' + C.fonce + '" stroke-width="34"/>' +
      '<path class="fi" pathLength="1" d="M236 1372 C150 1300 190 1196 322 1178" stroke="' + C.orange + '" stroke-width="16"/>' +
      '<path class="fi2" d="M268 1136 L330 1177 L282 1232" stroke="' + C.orange + '" stroke-width="16"/></g></svg>' +
      '<div class="abs row" style="left:0;top:1376px;width:1080px;height:150px"><div class="pill"><span class="pt">Laquelle est pour toi ?</span></div></div>');
    const pill = el.querySelector(".pill");
    fit(el.querySelector(".pt"), 840, 40);
    windowed(tl, el, t0, t0 + dur);
    tl.fromTo(pill, { scale: 0, rotation: -9 }, { scale: 1, rotation: -2.5, duration: 0.45, ease: "back.out(2.1)", immediateRender: t0 <= 0.001 }, t0 + 0.05);
    tl.to(pill, { rotation: 1.5, duration: 0.45, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.round((dur - 1.2) / 0.45) | 1) }, t0 + 0.55);
    const strokes = el.querySelectorAll(".fo, .fi"), heads = el.querySelectorAll(".fo2, .fi2"), fl = el.querySelector(".fl");
    gsap.set(strokes, { attr: { "stroke-dasharray": 1, "stroke-dashoffset": 1 } });
    gsap.set([fl], { autoAlpha: 0 });
    gsap.set(heads, { autoAlpha: 0 });
    tl.set(fl, { autoAlpha: 1 }, t0 + 0.45);
    tl.to(strokes, { attr: { "stroke-dashoffset": 0 }, duration: 0.35, ease: "power2.out" }, t0 + 0.45);
    tl.set(heads, { autoAlpha: 1 }, t0 + 0.76);
    tl.to(fl, { x: 10, y: -12, duration: 0.4, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.round((dur - 1.6) / 0.4) | 1) }, t0 + 0.85);
    tl.set(fl, { autoAlpha: 0 }, t0 + dur - 0.42);
    tl.to(pill, { scale: 0, rotation: 10, duration: 0.34, ease: "back.in(1.8)", overwrite: "auto" }, t0 + dur - 0.4);
    return el;
  };

  /* 03 — Compteur 1 · 2 · 3 · +1 OFFERT */
  E.compteur = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 5, y = o.y || 1448;
    const xs = [150, 345, 540], d = 158;
    let h = "";
    xs.forEach(function (x, i) {
      h += '<div class="abs past" style="left:' + (x - d / 2) + "px;top:" + (y - d / 2) + "px;width:" + d + "px;height:" + d + 'px"><span>' + (i + 1) + "</span></div>";
    });
    [247, 442, 668].forEach(function (x, i) {
      const s = i === 2 ? 74 : 56, t = s * 0.32, col = i === 2 ? C.rouge : C.choc;
      h += '<svg class="abs plus" width="' + s + '" height="' + s + '" viewBox="' + -s / 2 + " " + -s / 2 + " " + s + " " + s +
        '" style="left:' + (x - s / 2) + "px;top:" + (y - s / 2) + 'px"><path fill="' + col + '" d="M' + -t / 2 + " " + -s / 2 + "h" + t + "v" + (s - t) / 2 +
        "h" + (s - t) / 2 + "v" + t + "h" + -(s - t) / 2 + "v" + (s - t) / 2 + "h" + -t + "v" + -(s - t) / 2 + "h" + -(s - t) / 2 + "v" + -t + "h" + (s - t) / 2 + 'z"/></svg>';
    });
    const R = 142, cx = 880, S = 2 * R + 40;
    h += '<div class="abs cseal" style="left:' + (cx - S / 2) + "px;top:" + (y - S / 2) + "px;width:" + S + "px;height:" + S + 'px">' + sealSVG(R, 16) +
      '<div class="abs btxt" style="left:0;top:0;width:' + S + "px;height:" + S + 'px"><div class="b1" style="font-size:' + R * 0.92 + 'px">+1</div>' +
      '<div class="b2" style="font-size:' + R * 0.36 + 'px">OFFERT</div></div></div>';
    const el = add(root, h);
    const past = el.querySelectorAll(".past"), plus = el.querySelectorAll(".plus"), seal = el.querySelector(".cseal");
    windowed(tl, el, t0, o.exit === false ? null : t0 + dur);
    gsap.set([past, plus, seal], { scale: 0 });
    const step = o.step || 0.5;
    past.forEach(function (p, i) {
      tl.to(p, { scale: 1, duration: 0.36, ease: "back.out(2.6)" }, t0 + 0.12 + i * step);
      if (i < 2) tl.to(plus[i], { scale: 1, duration: 0.25, ease: "back.out(2.6)" }, t0 + 0.12 + i * step + 0.28);
    });
    const ts = t0 + 0.12 + 3 * step;
    tl.to(plus[2], { scale: 1, rotation: 180, duration: 0.3, ease: "back.out(2.6)" }, ts - 0.05);
    tl.fromTo(seal, { scale: 0, rotation: -50 }, { scale: 1.14, rotation: 6, duration: 0.3, ease: "power3.out", immediateRender: false }, ts + 0.15);
    tl.to(seal, { scale: 1, rotation: -6, duration: 0.22, ease: "back.out(2.5)" }, ts + 0.45);
    burst(root, tl, ts + 0.32, cx, y, 9, R * 0.9, R * 1.7, 23, 50);
    const i0 = ts + 0.75, i1 = t0 + dur - (o.exit === false ? 0 : 0.5), n = Math.max(1, Math.floor((i1 - i0) / 0.55));
    tl.to(seal, { scale: 1.07, duration: (i1 - i0) / (2 * n), ease: "sine.inOut", yoyo: true, repeat: 2 * n - 1 }, i0);
    if (o.exit !== false) tl.to([past, plus, seal], { scale: 0, duration: 0.3, ease: "back.in(2)", stagger: 0.03, overwrite: "auto" }, t0 + dur - 0.48);
    return el;
  };

  /* 06 — Final bas : vague chocolat en bas, logo + « LES BÛCHETTES de Noël » + pastille « 3+1 OFFERT » */
  E.finalBas = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 5, yb = 1304;
    const el = add(root,
      '<div class="abs band" style="left:0;top:0;width:1080px;height:1920px">' +
      '<svg class="abs wv" width="2600" height="1800" viewBox="-200 1100 2600 1800" style="left:-200px;top:1100px">' +
      '<path d="' + wavePath("bottom", yb - 34, 28, 2.2, -200, 2400) + '" fill="' + C.caramel + '"/>' +
      '<path d="' + wavePath("bottom", yb - 13, 28, 1.85, -200, 2400) + '" fill="' + C.sable + '"/>' +
      '<path d="' + wavePath("bottom", yb, 28, 1.6, -200, 2400) + '" fill="' + C.choc + '"/></svg>' +
      '<img class="abs logo" src="' + LOGO + '" alt="Galzin" style="left:56px;top:1362px;width:212px;height:212px"/>' +
      '<div class="abs l1" style="left:300px;top:1356px"><span class="l1a">LES BÛCHETTES</span><span class="l1b">de Noël</span></div>' +
      '<div class="abs l2" style="left:300px;top:1462px"><div class="promo"><span>3+1 OFFERT</span></div></div></div>');
    const band = el.querySelector(".band"), wv = el.querySelector(".wv"), logo = el.querySelector(".logo");
    const l1 = el.querySelector(".l1"), promo = el.querySelector(".promo");
    fit(l1, 1080 - 300 - 40, 40);
    windowed(tl, el, t0, o.exit ? t0 + dur : null);
    tl.fromTo(band, { y: 780 }, { y: 0, duration: 0.7, ease: "back.out(1.15)", immediateRender: t0 <= 0.001 }, t0);
    tl.fromTo(wv, { x: 0 }, { x: -70 * dur, duration: dur, ease: "none", immediateRender: false }, t0);
    tl.fromTo(logo, { scale: 0, rotation: -40 }, { scale: 1, rotation: 0, duration: 0.5, ease: "back.out(1.9)" }, t0 + 0.4);
    tl.fromTo(l1, { x: 90, opacity: 0 }, { x: 0, opacity: 1, duration: 0.45, ease: "power3.out" }, t0 + 0.55);
    tl.fromTo(promo, { scale: 0, rotation: -8 }, { scale: 1, rotation: -2, duration: 0.42, ease: "back.out(2.4)" }, t0 + 0.9);
    const i0 = t0 + 1.4, i1 = t0 + dur - (o.exit ? 0.6 : 0), n = Math.max(1, Math.floor((i1 - i0) / 0.55));
    tl.to(promo, { scale: 1.07, duration: (i1 - i0) / (2 * n), ease: "sine.inOut", yoyo: true, repeat: 2 * n - 1 }, i0);
    if (o.exit) tl.to(band, { y: 800, duration: 0.5, ease: "back.in(1.1)" }, t0 + dur - 0.55);
    return el;
  };

  /* 07 — Neige (boucle parfaite sur `loop` secondes) */
  E.neige = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 10, L = o.loop || 10, N = o.n || 46, R = rng(o.seed || 1938);
    const el = add(root, "", "neige");
    windowed(tl, el, t0, o.dur ? t0 + dur : null);
    const fl = [];
    for (let i = 0; i < N; i++) {
      const big = R() < 0.36;
      const s = big ? 36 + R() * 26 : 11 + R() * 17;
      const w = document.createElement("div");
      w.className = "abs";
      w.style.cssText = "left:0;top:0;width:" + s + "px;height:" + s + "px";
      if (big) {
        let p = "";
        for (let k = 0; k < 3; k++) {
          const a = (k * Math.PI) / 3, c = Math.cos(a), sn = Math.sin(a);
          p += "M" + (-16 * c).toFixed(2) + " " + (-16 * sn).toFixed(2) + "L" + (16 * c).toFixed(2) + " " + (16 * sn).toFixed(2);
          [1, -1].forEach(function (sg) {
            const bx = sg * 10 * c, by = sg * 10 * sn;
            [0.9, -0.9].forEach(function (da) {
              p += "M" + bx.toFixed(2) + " " + by.toFixed(2) + "L" + (bx + sg * 6 * Math.cos(a + da)).toFixed(2) + " " + (by + sg * 6 * Math.sin(a + da)).toFixed(2);
            });
          });
        }
        w.innerHTML = '<svg width="' + s + '" height="' + s + '" viewBox="-20 -20 40 40" style="display:block;overflow:visible"><path d="' + p +
          '" fill="none" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round"/></svg>';
      } else {
        w.innerHTML = '<svg width="' + s + '" height="' + s + '" viewBox="-10 -10 20 20" style="display:block"><circle r="9.5" fill="#FFFFFF"/></svg>';
      }
      el.appendChild(w);
      fl.push({ w: w, x0: -40 + R() * 1160, n: big ? 2 : R() < 0.5 ? 1 : 2, ph: R(), amp: 18 + R() * 46, k: 1 + Math.floor(R() * 3), ph2: R() * TAU, rot: big ? (R() < 0.5 ? 1 : -1) * 60 * (1 + Math.floor(R() * 3)) : 0, s: s });
    }
    const st = { p: 0 };
    function place() {
      const t = st.p * dur;
      for (let i = 0; i < fl.length; i++) {
        const f = fl[i];
        const u = (f.ph + (f.n * t) / L) % 1;
        const y = -70 + u * 2060;
        const x = f.x0 + f.amp * Math.sin((TAU * f.k * t) / L + f.ph2);
        f.w.style.transform = "translate(" + x.toFixed(2) + "px," + y.toFixed(2) + "px) rotate(" + ((f.rot * t) / L).toFixed(2) + "deg)";
      }
    }
    place();
    tl.fromTo(st, { p: 0 }, { p: 1, duration: dur, ease: "none", onUpdate: place, immediateRender: false }, t0);
    return el;
  };

  /* 08 — Étincelles dorées autour de la bûchette */
  E.etincelles = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 3, cx = o.cx || 540, cy = o.cy || 960, R = rng(o.seed || 42), N = o.n || 16;
    const el = add(root, "", "etinc");
    windowed(tl, el, t0, t0 + dur);
    for (let i = 0; i < N; i++) {
      const a = (i / N) * TAU + R() * 0.3;
      const rx = 300 + R() * 150, ry = 330 + R() * 190;
      const s = 46 + R() * 78;
      const w = document.createElement("div");
      w.className = "abs";
      w.style.cssText = "left:" + (cx + rx * Math.cos(a) - s / 2) + "px;top:" + (cy + ry * Math.sin(a) - s / 2) + "px;width:" + s + "px;height:" + s + "px";
      w.innerHTML = star4(s, i % 3 === 0 ? C.creme : C.cu3, C.cu1, 2.2);
      el.appendChild(w);
      gsap.set(w, { scale: 0 });
      let t = t0 + R() * 0.9;
      while (t + 0.8 <= t0 + dur) {
        tl.fromTo(w, { scale: 0, rotation: 0 }, { scale: 1, rotation: 90, duration: 0.34, ease: "back.out(2.2)", immediateRender: false }, t);
        tl.to(w, { scale: 0, rotation: 180, duration: 0.32, ease: "power2.in" }, t + 0.4);
        t += 0.95 + R() * 0.5;
      }
    }
    return el;
  };
  E.burst = function (root, tl, t0, o) { o = o || {}; return burst(root, tl, t0, o.cx || 540, o.cy || 960, o.n || 8, o.r0 || 250, o.r1 || 440, o.seed || 9, o.size || 64); };

  /* 09 — Transition : vague chocolat qui traverse l'écran de bas en haut (coupe à 0,65 s) */
  E.transition = function (root, tl, t0, o) {
    const H = 3300;
    const top = function (y, amp, ph) { let d = ""; for (let x = -60; x <= 1140; x += 12) d += (d ? "L" : "M") + x + " " + (y + amp * fwave(x, ph)).toFixed(1); return d; };
    const bot = function (y, amp, ph) { let d = ""; for (let x = 1140; x >= -60; x -= 12) d += "L" + x + " " + (y + amp * fwave(x, ph)).toFixed(1); return d; };
    const el = add(root,
      '<div class="abs blk" style="left:0;top:0;width:1080px;height:' + H + 'px">' +
      '<svg class="abs" width="1200" height="' + H + '" viewBox="-60 0 1200 ' + H + '" style="left:-60px;top:0;overflow:visible">' +
      '<path d="' + top(70, 52, 0.4) + bot(H - 70, 52, 2.1) + 'Z" fill="' + C.caramel + '"/>' +
      '<path d="' + top(112, 52, 0.75) + bot(H - 112, 52, 2.5) + 'Z" fill="' + C.sable + '"/>' +
      '<path d="' + top(140, 52, 1.0) + bot(H - 140, 52, 2.8) + 'Z" fill="' + C.choc + '"/></svg>' +
      '<img class="abs logo" src="' + LOGO + '" alt="Galzin" style="left:340px;top:' + (H / 2 - 200) + 'px;width:400px;height:400px"/></div>');
    const blk = el.querySelector(".blk"), logo = el.querySelector(".logo");
    const mid = 960 - H / 2;
    windowed(tl, el, t0, t0 + 1.36);
    tl.fromTo(blk, { y: 1960 }, { y: mid + 60, duration: 0.5, ease: "sine.out", immediateRender: t0 <= 0.001 }, t0);
    tl.to(blk, { y: mid - 60, duration: 0.32, ease: "none" }, t0 + 0.5);
    tl.to(blk, { y: -H - 60, duration: 0.5, ease: "sine.in" }, t0 + 0.82);
    tl.fromTo(logo, { scale: 0, rotation: -30 }, { scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2)" }, t0 + 0.3);
    return el;
  };

  /* 10 — Étiquette cadeau suspendue « C'EST NOËL chez Galzin » */
  E.etiquette = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 4;
    const W = 640, H = 300, top = 285;
    const el = add(root,
      '<div class="abs swing" style="left:' + (540 - W / 2) + "px;top:0;width:" + W + "px;height:" + (top + H + 30) + 'px">' +
      '<svg class="abs" width="' + W + '" height="' + (top + 60) + '" viewBox="0 0 ' + W + " " + (top + 60) + '" style="left:0;top:0;overflow:visible">' +
      '<path d="M' + W / 2 + " -40 L" + W / 2 + " " + (top + 34) + '" stroke="' + C.fonce + '" stroke-width="18" stroke-linecap="round"/>' +
      '<path d="M' + W / 2 + " -40 L" + W / 2 + " " + (top + 34) + '" stroke="' + C.caramel + '" stroke-width="8" stroke-linecap="round"/></svg>' +
      '<div class="abs tag" style="left:0;top:' + top + "px;width:" + W + "px;height:" + H + 'px">' +
      '<div class="hole"></div><div class="tg1">C’EST NOËL</div><div class="tg2">chez Galzin</div></div></div>');
    const sw = el.querySelector(".swing");
    windowed(tl, el, t0, t0 + dur);
    gsap.set(sw, { transformOrigin: "50% 0%" });
    tl.fromTo(sw, { y: -720, rotation: 9 }, { y: 0, duration: 0.6, ease: "back.out(1.3)", immediateRender: t0 <= 0.001 }, t0);
    tl.to(sw, { rotation: -6, duration: 0.5, ease: "sine.inOut" }, t0 + 0.25);
    tl.to(sw, { rotation: 4, duration: 0.55, ease: "sine.inOut" }, t0 + 0.75);
    tl.to(sw, { rotation: -2.6, duration: 0.6, ease: "sine.inOut" }, t0 + 1.3);
    const n = Math.max(1, Math.round((dur - 2.5) / 0.7));
    tl.to(sw, { rotation: 1.6, duration: (dur - 2.45) / n, ease: "sine.inOut", yoyo: true, repeat: n - 1 }, t0 + 1.9);
    tl.to(sw, { y: -740, duration: 0.45, ease: "back.in(1.2)" }, t0 + dur - 0.5);
    twinkles(el, tl, t0 + 0.9, t0 + dur - 0.6, [[170, 285, 58], [915, 335, 50], [880, 600, 62], [196, 575, 44]], 17);
    return el;
  };

  /* 11 — Sticker « Miam ! » */
  E.miam = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 2.5, cx = o.cx || 240, cy = o.cy || 800, R = o.R || 150, S = 2 * R + 40;
    const id = "gz" + ++uid;
    let d = "";
    for (let i = 0; i < 28; i++) {
      const a = (i / 28) * TAU, r = i % 2 ? R * 0.8 : R;
      d += (i ? "L" : "M") + (r * 1.16 * Math.cos(a)).toFixed(1) + " " + (r * 0.86 * Math.sin(a)).toFixed(1);
    }
    const el = add(root,
      '<div class="abs mwrap" style="left:' + (cx - S / 2) + "px;top:" + (cy - S / 2) + "px;width:" + S + "px;height:" + S + 'px">' +
      '<svg class="abs" width="' + S + '" height="' + S + '" viewBox="' + -S / 2 + " " + -S / 2 + " " + S + " " + S + '" style="left:0;top:0;overflow:visible">' +
      '<defs><linearGradient id="' + id + '" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="' + C.orange + '"/><stop offset="1" stop-color="' + C.rouge + '"/></linearGradient></defs>' +
      '<path d="' + d + 'Z" fill="url(#' + id + ')" stroke="' + C.fonce + '" stroke-width="8" stroke-linejoin="round"/></svg>' +
      '<div class="abs mtxt" style="left:0;top:0;width:' + S + "px;height:" + S + 'px"><span style="font-size:' + R * 0.61 + 'px">Miam !</span></div></div>');
    const w = el.querySelector(".mwrap");
    windowed(tl, el, t0, t0 + dur);
    tl.fromTo(w, { scale: 0, rotation: -40 }, { scale: 1, rotation: -11, duration: 0.42, ease: "back.out(2.6)", immediateRender: t0 <= 0.001 }, t0 + 0.04);
    tl.to(w, { rotation: -5, scale: 1.06, duration: 0.3, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.round((dur - 1) / 0.3) | 1) }, t0 + 0.5);
    tl.to(w, { scale: 0, rotation: 30, duration: 0.3, ease: "back.in(2)", overwrite: "auto" }, t0 + dur - 0.36);
    return el;
  };

  /* 12 — Flèche dessinée */
  E.fleche = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 2.5;
    const el = add(root,
      '<svg class="abs" width="1080" height="1920" viewBox="0 0 1080 1920" style="left:0;top:0">' +
      '<g class="fl" fill="none" stroke-linecap="round" stroke-linejoin="round">' +
      '<path class="fo" pathLength="1" d="M960 560 C990 760 900 860 770 880" stroke="' + C.fonce + '" stroke-width="44"/>' +
      '<path class="fo2" d="M842 812 L762 882 L852 938" stroke="' + C.fonce + '" stroke-width="44"/>' +
      '<path class="fi" pathLength="1" d="M960 560 C990 760 900 860 770 880" stroke="' + C.creme + '" stroke-width="22"/>' +
      '<path class="fi2" d="M842 812 L762 882 L852 938" stroke="' + C.creme + '" stroke-width="22"/></g></svg>');
    const strokes = el.querySelectorAll(".fo, .fi"), heads = el.querySelectorAll(".fo2, .fi2"), fl = el.querySelector(".fl");
    windowed(tl, el, t0, t0 + dur);
    gsap.set(strokes, { attr: { "stroke-dasharray": 1, "stroke-dashoffset": 1 } });
    gsap.set([fl, heads], { autoAlpha: 0 });
    tl.set(fl, { autoAlpha: 1 }, t0 + 0.06);
    tl.to(strokes, { attr: { "stroke-dashoffset": 0 }, duration: 0.4, ease: "power2.out" }, t0 + 0.06);
    tl.set(heads, { autoAlpha: 1 }, t0 + 0.42);
    tl.to(fl, { x: -16, y: 12, duration: 0.36, ease: "sine.inOut", yoyo: true, repeat: Math.max(1, Math.round((dur - 0.9) / 0.36) | 1) }, t0 + 0.5);
    tl.set(fl, { autoAlpha: 0 }, t0 + dur - 0.06);
    return el;
  };

  /* 13 — End card plein écran (opaque, pas de fond vert) */
  E.endCard = function (root, tl, t0, o) {
    o = o || {};
    const dur = o.dur || 4;
    const el = add(root,
      '<div class="abs" style="left:0;top:0;width:1080px;height:1920px;background:' + C.choc + '"></div>' +
      '<svg class="abs wv" width="2600" height="1100" viewBox="-200 1300 2600 1100" style="left:-200px;top:1300px">' +
      '<path d="' + wavePath("bottom", 1596, 34, 2.2, -200, 2400) + '" fill="' + C.caramel + '"/>' +
      '<path d="' + wavePath("bottom", 1626, 34, 1.8, -200, 2400) + '" fill="' + C.sable + '"/></svg>' +
      '<div class="abs col" style="left:0;top:150px;width:1080px;height:760px">' +
      '<img class="logo" src="' + LOGO + '" alt="Galzin" style="width:300px;height:300px"/>' +
      '<div class="e1">LES BÛCHETTES</div>' +
      '<div class="e2">' + tirets("g", C.cu3, 0.62) + '<span class="e2s">de Noël</span>' + tirets("d", C.cu3, 0.62) + "</div></div>" +
      '<div class="abs e3" style="left:0;top:1716px;width:1080px;height:110px"><span>galzin.fr</span></div>');
    const logo = el.querySelector(".logo"), e1 = el.querySelector(".e1"), e2 = el.querySelector(".e2"), e3 = el.querySelector(".e3 span"), wv = el.querySelector(".wv");
    fit(e1, 980, 80);
    const chs = letters(e1);
    windowed(tl, el, t0, null);
    tl.fromTo(wv, { x: 0 }, { x: -60 * dur, duration: dur, ease: "none", immediateRender: false }, t0);
    tl.fromTo(logo, { scale: 0, rotation: -40 }, { scale: 1, rotation: 0, duration: 0.55, ease: "back.out(1.8)", immediateRender: t0 <= 0.001 }, t0 + 0.1);
    tl.fromTo(chs, { y: 90, opacity: 0 }, { y: 0, opacity: 1, duration: 0.42, ease: "back.out(1.8)", stagger: 0.03, immediateRender: t0 <= 0.001 }, t0 + 0.35);
    tl.fromTo(e2, { scale: 0.4, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.45, ease: "back.out(2)", immediateRender: t0 <= 0.001 }, t0 + 0.85);
    tl.fromTo(e3, { y: 50, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out", immediateRender: t0 <= 0.001 }, t0 + 1.7);
    const cx = 540, cy = 1228, R = 262;
    const b = add(root, badgeHTML(cx, cy, R, null));
    windowed(tl, b, t0 + 1.15, null);
    badgeAnim(root, b, tl, t0 + 1.15, dur - 1.15, cx, cy, R, -7, { exit: false });
    twinkles(el, tl, t0 + 1.4, t0 + dur, [[120, 250, 64], [960, 300, 52], [110, 1000, 50], [975, 930, 66], [170, 1500, 48], [930, 1520, 54]], 29);
    return el;
  };

  /* ---------- lancement ---------- */
  function fontsReady() {
    return Promise.all([
      document.fonts.load('100px "Anton"', "LES BÛCHETTES 3+1"),
      document.fonts.load('italic 700 100px "Zilla Slab"', "de Noël ?"),
      document.fonts.load('700 100px "Zilla Slab"', "galzin.fr"),
    ]).then(function () { return document.fonts.ready; });
  }
  function run(build) {
    const root = document.getElementById("root");
    const tl = gsap.timeline({ paused: true });
    return fontsReady().then(function () {
      build(root, tl, E);
      const total = parseFloat(root.getAttribute("data-duration"));
      if (tl.duration() < total) tl.to({}, { duration: total - tl.duration() }, tl.duration());
      window.__timelines = window.__timelines || {};
      window.__timelines[root.getAttribute("data-composition-id")] = tl;
      tl.seek(0);
    });
  }

  window.GZ = { C: C, E: E, run: run, burst: burst };
})();
