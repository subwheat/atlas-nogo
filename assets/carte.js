// Carte de l'atlas : les 41 énoncés d'Alpöge au centre, les no-go autour comme bornes.
(async function () {
  const root = document.getElementById("carte");
  const panel = document.getElementById("panel");
  const D = await (await fetch(window.ROOT + "data/atlas." + window.LANG + ".json")).json();
  const T = window.T, LP = window.LP;
  const NS = "http://www.w3.org/2000/svg";
  const el = (t, a = {}, p) => { const e = document.createElementNS(NS, t); for (const k in a) e.setAttribute(k, a[k]); if (p) p.appendChild(e); return e; };
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const VCOL = { "mort": "var(--mort)", "indéterminé": "var(--indet)", "vivant": "var(--vivant)", "vrai (connu)": "var(--vrai)", "vrai (peut-être neuf)": "var(--neuf)", "en cours": "var(--muted)" };

  const W = 1000, CX = 500, CY = 470, R1 = 225, R2 = 372;
  const free = D.fiches.filter(f => !f.enonces.length && !f.tous);
  const bands = [["farey", T.band_farey], ["kit", T.band_kit], ["autre", T.band_other]];
  const secOf = f => (f.section === "farey" || f.section === "kit") ? f.section : "autre";
  const perRow = 12, rowH = 46;
  const nRows = bands.reduce((s, [k]) => s + Math.ceil(free.filter(f => secOf(f) === k).length / perRow), 0);
  const H = 900 + bands.length * 34 + nRows * rowH;
  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", "aria-labelledby": "carte-t carte-d" }, root);
  el("title", { id: "carte-t" }, svg).textContent = document.title;
  el("desc", { id: "carte-d" }, svg).textContent = document.querySelector(".carte-wrap").previousElementSibling.previousElementSibling.textContent;
  const gL = el("g", {}, svg), gS = el("g", {}, svg), gN = el("g", {}, svg);

  // 1. Énoncés : un anneau, familles séparées par un vide.
  const fams = [...new Set(D.enonces.map(e => e.famille))];
  const slots = D.enonces.length + fams.length;
  const step = 2 * Math.PI / slots;
  const pos = {}; let k = 0;
  const famArcs = [];
  for (const f of fams) {
    const a0 = k;
    for (const e of D.enonces.filter(e => e.famille === f)) { pos[e.n] = -Math.PI / 2 + (k + 0.5) * step; k++; }
    famArcs.push([f, -Math.PI / 2 + ((a0 + k) / 2) * step]); k++;
  }
  const P = (a, r) => [CX + r * Math.cos(a), CY + r * Math.sin(a)];
  for (const [f, a] of famArcs) {
    const ca = Math.cos(a), [x, y] = P(a, R1 - (Math.abs(ca) > 0.3 ? 34 : 62));
    const t = el("text", { x, y: y + 4, class: "fam", "text-anchor": ca > 0.3 ? "end" : ca < -0.3 ? "start" : "middle" }, gS);
    t.textContent = f;
  }
  const ct = el("text", { x: CX, y: CY - 14, "text-anchor": "middle", style: "font:600 30px var(--mono);fill:var(--accent)" }, gS);
  ct.textContent = "41 × sorry";
  const ct2 = el("text", { x: CX, y: CY + 12, "text-anchor": "middle", style: "font:italic 13px var(--serif);fill:var(--muted)" }, gS);
  ct2.textContent = "statements_only.tar.gz";

  const bordered = {}; for (const f of D.fiches) for (const n of f.enonces) (bordered[n] ||= []).push(f);
  const stNode = {};
  for (const e of D.enonces) {
    const [x, y] = P(pos[e.n], R1);
    const g = el("g", { class: "st" + (bordered[e.n] ? " has" : ""), tabindex: 0, role: "button", "aria-label": `${T.enonce} ${e.n}, ${e.fichier}` }, gS);
    el("circle", { cx: x, cy: y, r: 12 }, g);
    el("text", { x, y: y + .5, "text-anchor": "middle", "dominant-baseline": "middle" }, g).textContent = e.n;
    el("title", {}, g).textContent = `${e.n}. ${e.fichier} : ${e.resume}`;
    g.dataset.n = e.n; stNode[e.n] = g;
  }

  // 2. Fiches reliées : angle moyen de leurs énoncés, puis écartées sans chevauchement.
  const linked = D.fiches.filter(f => f.enonces.length && !f.tous).map(f => {
    let sx = 0, sy = 0; for (const n of f.enonces) { sx += Math.cos(pos[n]); sy += Math.sin(pos[n]); }
    return { f, want: Math.atan2(sy, sx) };
  }).sort((a, b) => a.want - b.want || a.f.ord - b.f.ord);
  const sep = 0.083;
  let placed = linked.map(o => o.want);
  for (let it = 0; it < 200; it++) {
    let moved = false;
    for (let i = 1; i < placed.length; i++) if (placed[i] - placed[i - 1] < sep) {
      const d = (sep - (placed[i] - placed[i - 1])) / 2; placed[i] += d; placed[i - 1] -= d; moved = true;
    }
    if (!moved) break;
  }
  const ngNode = {};
  const drawNg = (f, x, y, anchorAngle) => {
    const g = el("g", { class: "ng", tabindex: 0, role: "link", "aria-label": `${f.id}, ${f.vlabel} : ${f.titre}` }, gN);
    const c = VCOL[f.verdict] || "var(--muted)";
    const hollow = f.verdict.startsWith("vrai") || f.verdict === "en cours";
    el("circle", { cx: x, cy: y, r: 7, fill: hollow ? "var(--paper)" : c, stroke: c, "stroke-dasharray": f.verdict === "en cours" ? "2.5 2" : "none" }, g);
    if (f.verdict === "vrai (peut-être neuf)") el("circle", { cx: x, cy: y, r: 3, fill: c }, g);
    let tx = x, ty = y, anchor = "middle";
    if (anchorAngle !== undefined) {
      const ca = Math.cos(anchorAngle); tx = x + 12 * ca; ty = y + 12 * Math.sin(anchorAngle) + 3.5;
      anchor = ca > 0.25 ? "start" : ca < -0.25 ? "end" : "middle";
      if (anchor === "middle") ty += Math.sin(anchorAngle) > 0 ? 6 : -4;
    } else ty = y + 22;
    el("text", { x: tx, y: ty, "text-anchor": anchor }, g).textContent = f.id;
    el("title", {}, g).textContent = `${f.id} · ${f.vlabel}\n${f.titre}`;
    g.addEventListener("click", () => location.href = `${LP}fiches/${f.id}.html`);
    g.addEventListener("keydown", ev => { if (ev.key === "Enter") location.href = `${LP}fiches/${f.id}.html`; });
    g.addEventListener("mouseenter", () => focusOn({ fiche: f }));
    g.addEventListener("focus", () => focusOn({ fiche: f }));
    g.dataset.v = f.verdict; ngNode[f.id] = g;
    return g;
  };
  const links = [];
  linked.forEach((o, i) => {
    const a = placed[i], r = R2 + (i % 2) * 30;
    const [x, y] = P(a, r);
    drawNg(o.f, x, y, a);
    for (const n of o.f.enonces) {
      const [sx, sy] = P(pos[n], R1 + 13);
      const [mx, my] = P((pos[n] + a) / 2 + (Math.abs(pos[n] - a) > Math.PI ? Math.PI : 0), (R1 + r) / 2 + 10);
      const p = el("path", { d: `M${sx},${sy} Q${mx},${my} ${x},${y}`, class: "lk" + (o.f.indirect ? " ind" : ""), stroke: VCOL[o.f.verdict] }, gL);
      p.dataset.f = o.f.id; p.dataset.n = n; p.dataset.v = o.f.verdict; links.push(p);
    }
  });
  // Lecture de toute l'archive : au centre.
  D.fiches.filter(f => f.tous).forEach((f, i) => drawNg(f, CX + i * 40, CY + 50));

  // 3. Fiches hors archive : bandes sous la carte (Farey, kit, autres).
  let y0 = 860;
  for (const [sec, label] of bands) {
    const fs = free.filter(f => secOf(f) === sec);
    if (!fs.length) continue;
    el("line", { x1: 60, x2: W - 60, y1: y0, y2: y0, stroke: "var(--rule)" }, gN);
    el("text", { x: 60, y: y0 + 22, class: "fam", style: "font-size:14px" }, gN).textContent = label;
    y0 += 46;
    fs.forEach((f, i) => {
      const row = Math.floor(i / perRow), col = i % perRow;
      drawNg(f, 90 + col * ((W - 180) / (perRow - 1)), y0 + row * rowH);
    });
    y0 += Math.ceil(fs.length / perRow) * rowH;
  }

  // 4. Interactions.
  const hidden = new Set();
  function applyFilter() {
    for (const id in ngNode) ngNode[id].style.display = hidden.has(ngNode[id].dataset.v) ? "none" : "";
    for (const p of links) p.style.display = hidden.has(p.dataset.v) ? "none" : "";
  }
  function focusOn(sel) {
    root.classList.add("focus");
    root.querySelectorAll(".on").forEach(e => e.classList.remove("on"));
    if (sel.n) {
      stNode[sel.n].classList.add("on");
      links.filter(p => p.dataset.n == sel.n).forEach(p => { p.classList.add("on"); ngNode[p.dataset.f].classList.add("on"); });
      const e = D.enonces.find(e => e.n == sel.n), fs = bordered[sel.n] || [];
      panel.innerHTML = `<p class="meta">${T.enonce} ${e.n} · ${esc(e.famille)}</p><h3><code>${esc(e.fichier)}</code></h3><p>${esc(e.resume)}</p>` +
        `<p class="meta">${T.constantes} : ${esc(e.constantes)} · ${T.ends} <span class="sorry">sorry</span></p>` +
        (fs.length ? `<p><b>${fs.length} ${fs.length > 1 ? T.bornesN : T.bornes1}</b></p><ul>${fs.map(f => `<li><a href="${LP}fiches/${f.id}.html">${f.id}</a> <span class="v ${f.vclass}">${esc(f.vlabel)}</span><br><span class="meta">${esc(f.titre)}</span></li>`).join("")}</ul>`
          : `<p class="meta">${T.none}</p>`);
    } else {
      const f = sel.fiche; ngNode[f.id].classList.add("on");
      links.filter(p => p.dataset.f === f.id).forEach(p => { p.classList.add("on"); stNode[p.dataset.n].classList.add("on"); });
      panel.innerHTML = `<p class="meta">${esc(f.id)} · ${esc(f.date)} · ${T.case} ${esc(f.case)}</p><h3>${esc(f.titre)}</h3>` +
        `<p><span class="v ${f.vclass}">${esc(f.vlabel)}</span></p><p class="meta">${T.bordered} : ${esc(f.enonce_txt)}</p>` +
        `<p><a href="${LP}fiches/${f.id}.html">${T.open}</a></p>`;
    }
  }
  for (const n in stNode) {
    const g = stNode[n];
    g.addEventListener("mouseenter", () => focusOn({ n }));
    g.addEventListener("focus", () => focusOn({ n }));
    g.addEventListener("click", () => focusOn({ n }));
  }
  svg.addEventListener("mouseleave", () => root.classList.remove("focus"));
  const lg = document.getElementById("legend"); lg.setAttribute("aria-label", T.filter);
  const counts = {}; for (const f of D.fiches) counts[f.verdict] = (counts[f.verdict] || 0) + 1;
  for (const v of Object.keys(VCOL)) {
    if (!counts[v]) continue;
    const b = document.createElement("button");
    b.setAttribute("aria-pressed", "true");
    b.innerHTML = `<span class="v ${D.vclass[v]}">${esc(D.vlabel[v])} (${counts[v]})</span>`;
    b.onclick = () => { const on = b.getAttribute("aria-pressed") === "true"; b.setAttribute("aria-pressed", String(!on)); on ? hidden.add(v) : hidden.delete(v); applyFilter(); };
    lg.appendChild(b);
  }
})();
