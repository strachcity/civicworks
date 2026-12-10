# Writes the working drawings for "What's our next theory of government?" as single,
# self-contained pages, one folder each. The shell (type, colours, light and dark, corner
# furniture, ?capture) is shared here; each page brings its own copy and drawing code.
#   python3 build.py
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

SHELL = r'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{intro} A working drawing for What's our next theory of government? on CIVICWORKS.">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{intro}">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300;400;500&display=swap">
<style>
  /* Same family as experiments.civicworks.co/navigation. One drawing, small type at the corners,
     one ink on paper, light and dark. Line weights 0.5 structure, 0.75 form, 1.1 emphasis. */
  :root {{
    --paper: #ffffff; --ink: #d63c23; --ink-text: #a92c17; --muted: #93402f;
    --tint: #f6c6b8; --tint-faint: rgba(246, 198, 184, 0.28); --focus: #1f3fd6;
    --font: "Hanken Grotesk", "Helvetica Neue", Helvetica, Arial, sans-serif;
    color-scheme: light;
  }}
  @media (prefers-color-scheme: dark) {{
    :root:not([data-theme="light"]) {{
      --paper: #120d0c; --ink: #ff7457; --ink-text: #ffa48f; --muted: #d88f7f;
      --tint: #4e241c; --tint-faint: rgba(110, 48, 36, 0.35); --focus: #9db4ff; color-scheme: dark;
    }}
  }}
  :root[data-theme="dark"] {{
    --paper: #120d0c; --ink: #ff7457; --ink-text: #ffa48f; --muted: #d88f7f;
    --tint: #4e241c; --tint-faint: rgba(110, 48, 36, 0.35); --focus: #9db4ff; color-scheme: dark;
  }}
  * {{ box-sizing: border-box; }}
  html, body {{ height: 100%; }}
  body {{ margin: 0; background: var(--paper); color: var(--ink-text); font-family: var(--font); font-size: 14px; line-height: 1.45; -webkit-font-smoothing: antialiased; }}
  .screen {{ position: relative; height: 100svh; min-height: 560px; overflow: hidden; }}
  .stage {{ position: absolute; inset: 96px 24px 76px; }}
  .stage svg {{ display: block; width: 100%; height: 100%; overflow: visible; }}
  .form {{ fill: none; stroke: var(--ink); stroke-width: .75; stroke-linejoin: round; stroke-linecap: round; }}
  .thin {{ fill: none; stroke: var(--ink); stroke-width: .5; stroke-linecap: round; }}
  .dot {{ fill: none; stroke: var(--ink); stroke-width: .75; stroke-dasharray: 1 3.5; stroke-linecap: round; }}
  .dash {{ fill: none; stroke: var(--ink); stroke-width: 1.1; stroke-dasharray: 6 5; stroke-linecap: round; }}
  .emph {{ stroke-width: 1.1; }}
  .paper {{ fill: var(--paper); }} .tint {{ fill: var(--tint); }} .faint {{ fill: var(--tint-faint); }}
  .hatch {{ fill: url(#hatch); }} .stipple {{ fill: url(#stipple); }} .solid {{ fill: var(--ink); }}
  .cap {{ font-family: var(--font); font-weight: 500; font-size: 13px; letter-spacing: .14em; fill: var(--ink-text); }}
  .word {{ font-family: var(--font); font-size: 22px; fill: var(--ink-text); }}
  .word.muted, .desc {{ fill: var(--muted); }}
  .desc {{ font-family: var(--font); font-size: 15px; }}
  .title {{ position: absolute; top: max(24px, env(safe-area-inset-top, 0px)); left: max(24px, env(safe-area-inset-left, 0px)); max-width: 380px; }}
  .title h1 {{ font-size: 20px; font-weight: 400; letter-spacing: -.005em; line-height: 1.2; margin: 0; }}
  .title p {{ font-size: 13px; color: var(--muted); margin: 6px 0 0; }}
  .meta {{ position: absolute; top: max(20px, env(safe-area-inset-top, 0px)); right: max(20px, env(safe-area-inset-right, 0px)); display: flex; gap: 12px; align-items: center; font-size: 11px; letter-spacing: .14em; text-transform: uppercase; color: var(--muted); }}
  .ctrl {{ position: absolute; left: 50%; transform: translateX(-50%); bottom: max(20px, env(safe-area-inset-bottom, 0px)); display: flex; gap: 2px; align-items: center; }}
  button.t {{ font: inherit; font-size: 12.5px; letter-spacing: normal; text-transform: none; color: var(--ink-text); background: transparent; border: 0; border-radius: 999px; padding: 6px 12px; min-height: 36px; cursor: pointer; white-space: nowrap; }}
  button.t:hover {{ background: var(--tint-faint); }}
  button.t[aria-pressed="true"] {{ box-shadow: inset 0 0 0 .75px var(--ink); }}
  button.t:focus-visible, .about summary:focus-visible {{ outline: 2px solid var(--focus); outline-offset: 2px; border-radius: 4px; }}
  .about {{ position: absolute; right: max(24px, env(safe-area-inset-right, 0px)); bottom: max(20px, env(safe-area-inset-bottom, 0px)); text-align: right; }}
  .about summary {{ list-style: none; cursor: pointer; font-size: 12.5px; padding: 8px 4px; min-height: 36px; }}
  .about summary::-webkit-details-marker {{ display: none; }}
  .about .panel {{ position: absolute; right: 0; bottom: 44px; width: min(340px, calc(100vw - 48px)); text-align: left; background: var(--paper); border: .75px solid var(--ink); padding: 14px 16px; font-size: 12.5px; color: var(--muted); }}
  .about .panel p {{ margin: 0 0 8px; }} .about .panel p:last-child {{ margin: 0; }}
  .about a {{ color: var(--ink-text); }}
  @media (max-width: 719px) {{
    .title {{ left: 16px; max-width: 230px; }} .title h1 {{ font-size: 17px; }} .title p {{ font-size: 12px; }}
    .stage {{ inset: 120px 8px 90px; }} .ctrl {{ left: 8px; transform: none; }}
  }}
  /* ?capture drops the furniture so the drawing can be screenshotted for the essay */
  .capture .title, .capture .meta, .capture .ctrl, .capture .about {{ display: none; }}
  .capture .stage {{ inset: 24px; }}
  .sr-only {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }}
</style>
</head>
<body>
<main class="screen">
  <div class="stage" role="img" aria-labelledby="fig-t" aria-describedby="fig-d">
    <span class="sr-only" id="fig-t">{title}</span>
    <p class="sr-only" id="fig-d">{alt}</p>
    <svg id="scene" viewBox="0 0 1400 760" preserveAspectRatio="xMidYMid meet" aria-hidden="true"></svg>
  </div>
  <header class="title">
    <h1>{title}</h1>
    <p>{intro}</p>
  </header>
  <div class="meta"><span class="v">v0.1.0</span><button type="button" class="t" id="theme">Dark</button></div>
  {ctrl}
  <details class="about">
    <summary>About</summary>
    <div class="panel">
      <p>A working drawing from <a href="https://www.civicworks.co/">CIVICWORKS</a>, for What's our next theory of government?</p>
      {about}
      <p>v0.1.0</p>
    </div>
  </details>
</main>
<script>
(function () {{
  "use strict";
  var NS = "http://www.w3.org/2000/svg", svg = document.getElementById("scene");
  var reduced = !!(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  function el(name, attrs, parent) {{ var n = document.createElementNS(NS, name); for (var k in attrs) n.setAttribute(k, attrs[k]); (parent || svg).appendChild(n); return n; }}
  function line(pts) {{ return pts.map(function (p, i) {{ return (i ? "L" : "M") + (+p[0]).toFixed(1) + " " + (+p[1]).toFixed(1); }}).join(" "); }}
  function text(str, x, y, cls, anchor, parent) {{ var t = el("text", {{ x: x, y: y, "class": cls, "text-anchor": anchor || "start" }}, parent); t.textContent = str; return t; }}
  function clear() {{
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    var d = el("defs", {{}});
    var h = el("pattern", {{ id: "hatch", width: 4, height: 4, patternUnits: "userSpaceOnUse", patternTransform: "rotate(-45)" }}, d);
    el("line", {{ x1: 0, y1: 0, x2: 0, y2: 4, style: "stroke:var(--ink)", "stroke-width": .5, opacity: .75 }}, h);
    var s = el("pattern", {{ id: "stipple", width: 5, height: 5, patternUnits: "userSpaceOnUse" }}, d);
    el("circle", {{ cx: 1.2, cy: 1.2, r: .65, style: "fill:var(--ink)" }}, s);
    el("circle", {{ cx: 3.7, cy: 3.7, r: .65, style: "fill:var(--ink)" }}, s);
  }}
  function leader(x1, y1, x2, y2, parent) {{
    el("path", {{ d: line([[x1, y1], [x2, y2]]), "class": "dot" }}, parent);
    el("circle", {{ cx: x2, cy: y2, r: 3.6, "class": "form paper" }}, parent);
  }}
  function person(x, y, s, g) {{
    s = s || 1; var bw = 11 * s, bh = 34 * s;
    el("path", {{ d: "M" + (x - bw / 2) + " " + y + " L" + (x - bw / 2) + " " + (y - bh + bw / 2) + " A " + bw / 2 + " " + bw / 2 + " 0 0 1 " + (x + bw / 2) + " " + (y - bh + bw / 2) + " L" + (x + bw / 2) + " " + y + " Z", "class": "form paper" }}, g);
    el("circle", {{ cx: x, cy: y - bh - 7.5 * s, r: 6 * s, "class": "form paper" }}, g);
  }}
  function arrow(x1, y1, x2, y2, cls, parent) {{
    el("path", {{ d: line([[x1, y1], [x2 - 8, y2]]), "class": cls || "form" }}, parent);
    el("path", {{ d: "M" + x2 + " " + y2 + " l-9 -4.5 l0 9 Z", "class": "solid" }}, parent);
  }}

{draw}

  // ---- theme toggle, remembered per viewer where storage allows
  var root = document.documentElement, themeBtn = document.getElementById("theme");
  function isDark() {{ var t = root.getAttribute("data-theme"); if (t) return t === "dark"; return !!(window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches); }}
  function labelTheme() {{ themeBtn.textContent = isDark() ? "Light" : "Dark"; themeBtn.setAttribute("aria-label", isDark() ? "Switch to light mode" : "Switch to dark mode"); }}
  try {{ var saved = localStorage.getItem("nav-theme"); if (saved) root.setAttribute("data-theme", saved); }} catch (e) {{}}
  var qt = /[?&]theme=(light|dark)/.exec(location.search); if (qt) root.setAttribute("data-theme", qt[1]);
  labelTheme();
  themeBtn.addEventListener("click", function () {{
    var next = isDark() ? "light" : "dark"; root.setAttribute("data-theme", next);
    try {{ localStorage.setItem("nav-theme", next); }} catch (e) {{}}
    labelTheme();
  }});
  if (/[?&]capture/.test(location.search)) root.classList.add("capture");
  start();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(redraw);
}})();
</script>
</body>
</html>
'''

# A shared way to run cases along a path, for the two pages where cases move. Play and pause
# sit at the bottom; reduced motion shows them standing still.
FLOW = r'''
  var playing = !reduced && !/[?&]capture/.test(location.search), t0 = null, last = 0, raf = null;
  var playBtn = document.getElementById("play");
  function setPlay(on) { playing = on; playBtn.textContent = on ? "Pause" : "Play"; playBtn.setAttribute("aria-pressed", String(on)); if (on) { t0 = null; raf = requestAnimationFrame(loop); } }
  function loop(now) { if (!playing) return; if (t0 === null) t0 = now - last * 1000; last = (now - t0) / 1000; frame(last); raf = requestAnimationFrame(loop); }
  function redraw() { frame(last); }
  function start() { last = START; frame(last); playBtn.addEventListener("click", function () { setPlay(!playing); }); setPlay(playing); }
'''

PAGES = {}

# ---- 2. Eras of abundance
PAGES["eras"] = dict(
    title="Eras of abundance",
    intro="Each era made something scarce abundant. Institutions caught up later, each time.",
    alt="A timeline of five eras. The printing press made knowledge abundant, industrialisation physical power, computers information, the internet access, and AI cognitive labour, which is left open. Two stepped lines rise across them. What technology makes abundant steps up at the start of each era, and how institutions are organised steps up later, so a hatched gap of lag opens each time. In the AI era the institutions line hasn't stepped up yet.",
    about="<p>Our own drawing, after Carlota Perez.</p>",
    ctrl="",
    draw=r'''
  var ERAS = [["Printing press", "Knowledge"], ["Industrialisation", "Physical power"], ["Computers", "Information"], ["Internet", "Access"], ["AI", "Cognitive labour"]];
  function draw() {
    clear();
    var X0 = 120, X1 = 1300, w = (X1 - X0) / ERAS.length, base = 640, rise = 84, lag = .55;
    function ease(t) { t = Math.max(0, Math.min(1, t)); return t * t * (3 - 2 * t); }
    // a stepped line that climbs one step per era, each step easing up over part of the era
    function stair(offset, steps, open) {
      var pts = [];
      for (var x = X0; x <= X1 + .1; x += 4) {
        var y = base;
        for (var i = 0; i < steps; i++) y -= rise * ease((x - (X0 + i * w + offset * w)) / (w * .32));
        pts.push([x, y]);
      }
      return pts;
    }
    var tech = stair(.04, 5), inst = stair(lag, 4);
    // the lag between them, hatched
    el("path", { d: line(tech) + " " + line(inst.slice().reverse()).replace("M", "L") + " Z", "class": "hatch" });
    el("path", { d: line(tech), "class": "form emph" });
    el("path", { d: line(inst.filter(function (p) { return p[0] <= X0 + 4.62 * w; })), "class": "dash" });
    // in the AI era, institutions haven't moved yet
    el("path", { d: line([[X0 + 4.62 * w, base - 4 * rise], [X1, base - 4 * rise]]), "class": "dot" });
    ERAS.forEach(function (e, i) {
      var x = X0 + i * w;
      el("path", { d: line([[x, 120], [x, base + 20]]), "class": "thin", opacity: .5 });
      text(e[0].toUpperCase(), x + 14, 132, "cap");
      var open = i === ERAS.length - 1;
      var t = text(e[1], x + 14, 164, "word");
      if (open) { t.setAttribute("class", "word muted"); el("rect", { x: x + 6, y: 140, width: w - 24, height: 36, rx: 3, "class": "dot" }); }
    });
    // legend
    var y = 712;
    el("path", { d: line([[120, y], [168, y]]), "class": "form emph" }); text("What technology makes abundant", 180, y + 5, "desc");
    el("path", { d: line([[470, y], [518, y]]), "class": "dash" }); text("How institutions are organised", 530, y + 5, "desc");
    el("rect", { x: 810, y: y - 9, width: 48, height: 18, "class": "hatch" }); text("The lag", 870, y + 5, "desc");
    text("After Carlota Perez", 1300, y + 5, "desc", "end");
  }
  function redraw() { draw(); }
  function start() { draw(); }
''')

# ---- 3. The transactional service
PAGES["transactional"] = dict(
    title="The transactional service",
    intro="Identical cases moving through stages. Transformation has mostly polished the handovers between them.",
    alt="Five stages in a row, application, queue, review, queue and decision. Identical square cases move along from one to the next, waiting in the queues. The handovers between stages are drawn bright and polished.",
    about="<p>Play moves the cases along. They wait in the queues whatever happens at the handovers.</p>",
    ctrl='<div class="ctrl"><button type="button" class="t" id="play" aria-pressed="true">Pause</button></div>',
    draw=FLOW + r'''
  var START = 24, STAGES = ["Application", "Queue", "Review", "Queue", "Decision"];
  var BX = 150, BW = 170, GAP = 82, BY = 330, BH = 110;
  function boxX(i) { return BX + i * (BW + GAP); }
  function frame(t) {
    clear();
    // the handovers, polished
    for (var i = 0; i < STAGES.length - 1; i++) {
      var x1 = boxX(i) + BW, x2 = boxX(i + 1);
      el("rect", { x: x1 + 10, y: BY + BH / 2 - 9, width: x2 - x1 - 20, height: 18, rx: 9, "class": "form tint emph" });
      el("path", { d: line([[x1 + 20, BY + BH / 2 - 3], [x2 - 26, BY + BH / 2 - 3]]), "class": "thin", style: "stroke:var(--paper)", "stroke-width": 1.4 });
    }
    STAGES.forEach(function (s, i) {
      var q = s === "Queue";
      el("rect", { x: boxX(i), y: BY, width: BW, height: BH, "class": q ? "dot" : "form paper" });
      text(s.toUpperCase(), boxX(i) + BW / 2, BY - 18, "cap", "middle");
    });
    // identical cases. A few in each stage, many more waiting in the queues, and one sliding
    // smoothly along each polished handover
    function kase(x, y) { el("rect", { x: x, y: y, width: 22, height: 22, rx: 2, "class": "form paper" }); }
    var HOLD = [2, 8, 1, 7, 1];
    HOLD.forEach(function (n, i) {
      for (var k = 0; k < n; k++) kase(boxX(i) + 18 + (k % 4) * 36, BY + 22 + Math.floor(k / 4) * 40 + (n < 4 ? 18 : 0));
    });
    for (i = 0; i < STAGES.length - 1; i++) {
      var hx1 = boxX(i) + BW + 10, hx2 = boxX(i + 1) - 10, f = (t * .35 + i * .27) % 1;
      kase(hx1 + f * (hx2 - hx1 - 22), BY + BH / 2 - 11);
    }
    leader(560, 560, boxX(1) + BW + GAP / 2, BY + BH / 2 + 10);
    text("TRANSFORMATION", 548, 566, "cap", "end");
    text("Smoother handovers, the same stages", 548, 590, "desc", "end");
    var y = 690;
    el("rect", { x: 150, y: y - 11, width: 22, height: 22, rx: 2, "class": "form paper" }); text("A case, each one the same", 186, y + 5, "desc");
    el("rect", { x: 450, y: y - 9, width: 48, height: 18, rx: 9, "class": "form tint emph" }); text("A handover", 510, y + 5, "desc");
  }
''')

# ---- 4. Above and below the line
PAGES["line"] = dict(
    title="Above and below the line",
    intro="Design has got good at the materials above the line. Those below it we've largely left alone.",
    alt="A single line across the page. Above it, information, interfaces, journeys, data, rules and components. Below it, faint and dotted, judgement, risk, decision rights, operations, organisational structure and culture.",
    about="<p>The last fifteen years were mostly above the line. The next are below it.</p>",
    ctrl="",
    draw=r'''
  var ABOVE = ["Information", "Interfaces", "Journeys", "Data", "Rules", "Components"];
  var BELOW = ["Judgement", "Risk", "Decision rights", "Operations", "Organisational structure", "Culture"];
  function draw() {
    clear();
    var L = 120, R = 1300, Y = 380, cols = 3, cw = (R - 420) / cols;
    el("path", { d: line([[L, Y], [R, Y]]), "class": "form", "stroke-width": 1.4 });
    text("TRANSACTIONS", L, Y - 40, "cap"); text("The last fifteen years", L, Y - 16, "desc");
    text("DECISIONS", L, Y + 46, "cap"); text("The next ten to fifteen years", L, Y + 70, "desc");
    ABOVE.forEach(function (w, i) { text(w, 420 + (i % cols) * cw, Y - 92 + Math.floor(i / cols) * 46, "word"); });
    BELOW.forEach(function (w, i) {
      var x = 420 + (i % cols) * cw, y = Y + 70 + Math.floor(i / cols) * 46;
      var t = text(w, x, y, "word muted");
      var bw = t.getComputedTextLength ? t.getComputedTextLength() : 120;
      el("path", { d: line([[x, y + 8], [x + bw, y + 8]]), "class": "dot" });
    });
    var y = 690;
    text("Above the line, what design has got good at", L, y, "desc");
    el("path", { d: line([[L + 440, y - 5], [L + 470, y - 5]]), "class": "dot" }); text("Below it, largely left alone", L + 482, y, "desc");
  }
  function redraw() { draw(); }
  function start() { draw(); }
''')

# ---- 5. A service organised around decisions
PAGES["decisions"] = dict(
    title="A service organised around decisions",
    intro="The same cases, now telling apart how uncertain and risky each one is, and routed by that.",
    alt="Cases of different kinds enter on the left into evidence and risk assessment, owned by one team. From there they're routed three ways. Low uncertainty and low consequence cases are decided on what we already know. Cases with some uncertainty get proportionate evidence. High uncertainty or high consequence cases get clinical judgement.",
    about="<p>A generic service, not a real process. Play moves the cases through.</p>",
    ctrl='<div class="ctrl"><button type="button" class="t" id="play" aria-pressed="true">Pause</button></div>',
    draw=FLOW + r'''
  var START = 9;
  var ROUTES = [
    ["Low uncertainty, low consequence", "Decided on what we already know", "paper"],
    ["Some uncertainty", "Proportionate evidence", "stipple"],
    ["High uncertainty or consequence", "Clinical judgement", "hatch"]
  ];
  var AX = 300, AY = 220, AW = 200, AH = 300, LANE = [250, 370, 490], RX = 1020;
  function frame(t) {
    clear();
    // owned by a team: one bracket round the whole thing
    el("rect", { x: AX - 30, y: AY - 70, width: RX + 280 - AX + 30, height: AH + 120, rx: 14, "class": "dot" });
    text("OWNED BY A TEAM", AX - 14, AY - 44, "cap");
    el("rect", { x: AX, y: AY, width: AW, height: AH, "class": "form paper emph" });
    text("EVIDENCE AND", AX + AW / 2, AY + AH / 2 - 6, "cap", "middle");
    text("RISK ASSESSMENT", AX + AW / 2, AY + AH / 2 + 16, "cap", "middle");
    ROUTES.forEach(function (r, i) {
      var y = LANE[i];
      el("path", { d: line([[AX + AW, y], [RX - 10, y]]), "class": "thin" });
      el("path", { d: "M" + RX + " " + y + " l-9 -4.5 l0 9 Z", "class": "solid" });
      text(r[0], AX + AW + 30, y - 24, "desc");
      el("rect", { x: RX, y: y - 26, width: 260, height: 52, "class": "form " + (i === 2 ? "tint" : "paper") });
      text(r[1], RX + 130, y + 6, "desc", "middle");
    });
    // cases arrive mixed, are assessed, then go their own way
    var kinds = [0, 2, 0, 1, 0, 0, 1, 2, 0, 1, 0, 0], P = 1.1;
    for (var k = 0; k < 40; k++) {
      var age = t - k * P; if (age < 0 || age > 7) continue;
      var kind = kinds[k % kinds.length], c, cy;
      if (age < 2) { c = 120 + (age / 2) * (AX - 140); cy = 370; }
      else if (age < 3) { c = AX + 40 + (age - 2) * (AW - 80); cy = 370 + (LANE[kind] - 370) * (age - 2); }
      else { c = AX + AW + 20 + (age - 3) / 4 * (RX - AX - AW - 50); cy = LANE[kind]; }
      if (c > RX - 20 || (c > AX - 12 && c < AX + AW + 12)) continue;
      el("circle", { cx: c, cy: cy, r: 11, "class": "form " + ROUTES[kind][2] });
      el("circle", { cx: c, cy: cy, r: 11, "class": "form" });
    }
    var y = 690;
    ROUTES.forEach(function (r, i) {
      var x = 150 + i * 330;
      el("circle", { cx: x, cy: y - 5, r: 10, "class": "form " + r[2] }); el("circle", { cx: x, cy: y - 5, r: 10, "class": "form" });
      text(["A routine case", "Some uncertainty", "High uncertainty or risk"][i], x + 20, y, "desc");
    });
  }
''')

# ---- 6. The institution or the citizen
PAGES["citizen"] = dict(
    title="The institution or the citizen",
    intro="One problem, chopped up across separate functions, or held whole by a small team with expertise around it.",
    alt="Two halves. On the left, organised around the institution, a citizen's problem is cut into four pieces, each sent to a separate function, policy and decision authority, service design and ownership, enabling functions and service delivery. On the right, organised around the citizen, the same problem is held whole by a small team, with specialist expertise arranged around them.",
    about="<p>The same problem on both sides. Only how we're organised around it changes.</p>",
    ctrl="",
    draw=r'''
  var FUNCS = ["Policy and decision authority", "Service design and ownership", "Enabling functions", "Service delivery"];
  var EXPERT = ["Policy", "Technology", "Data", "Legal", "Specialist expertise"];
  function wedge(cx, cy, r, a0, a1) {
    var p = function (a) { return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; }, s = p(a0), e = p(a1);
    return "M" + cx + " " + cy + " L" + s[0] + " " + s[1] + " A " + r + " " + r + " 0 0 1 " + e[0] + " " + e[1] + " Z";
  }
  function draw() {
    clear();
    el("path", { d: line([[700, 100], [700, 640]]), "class": "thin", opacity: .5 });
    text("AROUND THE INSTITUTION", 350, 110, "cap", "middle");
    text("AROUND THE CITIZEN", 1050, 110, "cap", "middle");
    // left: the problem cut into pieces, each sent to a separate function
    person(120, 420, 1.2); var pcx = 190, pcy = 360, pr = 34;
    FUNCS.forEach(function (f, i) {
      var a0 = -Math.PI / 2 + i * Math.PI / 2, a1 = a0 + Math.PI / 2, mid = (a0 + a1) / 2;
      var ox = 9 * Math.cos(mid), oy = 9 * Math.sin(mid);
      el("path", { d: wedge(pcx + ox, pcy + oy, pr, a0, a1), "class": "form tint" });
      var fy = 190 + i * 110;
      el("path", { d: line([[pcx + ox + 20 * Math.cos(mid), pcy + oy + 20 * Math.sin(mid)], [400, fy + 28]]), "class": "dot" });
      el("rect", { x: 400, y: fy, width: 250, height: 56, "class": "form paper" });
      text(f, 525, fy + 33, "desc", "middle");
    });
    // right: the problem whole, held by a small team, expertise around them
    var cx = 1050, cy = 380;
    el("circle", { cx: cx, cy: cy, r: 200, "class": "dot" });
    el("circle", { cx: cx, cy: cy, r: 118, "class": "form faint" });
    el("circle", { cx: cx, cy: cy, r: 38, "class": "form tint emph" });
    [[-78, 40], [0, 92], [78, 40]].forEach(function (p) { person(cx + p[0], cy + p[1] + 10, 1.05); });
    EXPERT.forEach(function (e, i) {
      var a = -Math.PI / 2 + (i + .5) * 2 * Math.PI / EXPERT.length, x = cx + 200 * Math.cos(a), y = cy + 200 * Math.sin(a);
      el("circle", { cx: x, cy: y, r: 7, "class": "form paper" });
      text(e, x + (Math.cos(a) >= 0 ? 16 : -16), y + 5, "desc", Math.cos(a) >= 0 ? "start" : "end");
    });
    var y = 700;
    el("circle", { cx: 130, cy: y - 2, r: 11, "class": "form tint" }); text("A citizen's problem", 152, y + 4, "desc");
    el("circle", { cx: 420, cy: y - 2, r: 7, "class": "form paper" }); text("Specialist expertise", 436, y + 4, "desc");
    person(700, y + 12, .7); text("People", 716, y + 4, "desc");
  }
  function redraw() { draw(); }
  function start() { draw(); }
''')

for slug, p in PAGES.items():
    out = ROOT / slug
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(SHELL.format(**p))
    print("wrote", out / "index.html")
