// Plan de qualité des hits abc : chaque point est un triplet a + b = c avec rad(abc) < c.
(async function () {
  const T = window.T;
  const D = await (await fetch(window.ROOT + "data/hits.json")).json();
  const H = D.h.map(([a, b, c, r], i) => ({ i, a, b, c, r, q: Math.log(c) / Math.log(r), lc: Math.log10(c) }));
  const cv = document.getElementById("plot"), tip = document.getElementById("tip"), out = document.getElementById("detail");
  const ctx = cv.getContext("2d");
  const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const M = { l: 58, r: 18, t: 16, b: 44 };
  const X0 = 0.8, X1 = Math.ceil(Math.log10(D.cmax) * 2) / 2, Y0 = 1.0, Y1 = 1.66;
  let W, Hh, sel = null, hov = null, Q = 1.4;
  const sx = x => M.l + (x - X0) / (X1 - X0) * (W - M.l - M.r);
  const sy = y => Hh - M.b - (y - Y0) / (Y1 - Y0) * (Hh - M.t - M.b);

  function draw() {
    const dpr = window.devicePixelRatio || 1;
    W = cv.clientWidth; Hh = cv.clientHeight;
    cv.width = W * dpr; cv.height = Hh * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const ink = css("--ink"), muted = css("--muted"), rule = css("--rule"), acc = css("--accent"), paper = css("--paper");
    ctx.fillStyle = paper; ctx.fillRect(0, 0, W, Hh);
    ctx.font = "12px " + css("--mono"); ctx.lineWidth = 1;
    for (let e = Math.ceil(X0); e <= X1; e++) {
      const x = sx(e); ctx.strokeStyle = rule; ctx.beginPath(); ctx.moveTo(x, M.t); ctx.lineTo(x, Hh - M.b); ctx.stroke();
      ctx.fillStyle = muted; ctx.textAlign = "center"; ctx.fillText("10" + "⁰¹²³⁴⁵⁶⁷⁸⁹"[e], x, Hh - M.b + 18);
    }
    for (let q = 1.0; q <= Y1 + 1e-9; q += 0.1) {
      const y = sy(q); ctx.strokeStyle = rule; ctx.beginPath(); ctx.moveTo(M.l, y); ctx.lineTo(W - M.r, y); ctx.stroke();
      ctx.fillStyle = muted; ctx.textAlign = "right"; ctx.fillText(q.toFixed(1), M.l - 8, y + 4);
    }
    ctx.strokeStyle = acc; ctx.setLineDash([4, 4]); ctx.beginPath(); ctx.moveTo(M.l, sy(Q)); ctx.lineTo(W - M.r, sy(Q)); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = acc; ctx.textAlign = "left"; ctx.fillText("q = " + Q.toFixed(2), M.l + 6, sy(Q) - 6);
    ctx.fillStyle = muted; ctx.textAlign = "center"; ctx.font = "italic 13px " + css("--serif");
    ctx.fillText(T.xlab, (M.l + W - M.r) / 2, Hh - 8);
    ctx.save(); ctx.translate(16, (M.t + Hh - M.b) / 2); ctx.rotate(-Math.PI / 2); ctx.fillText(T.ylab, 0, 0); ctx.restore();
    ctx.globalAlpha = 0.5; ctx.fillStyle = ink;
    for (const h of H) if (h.q < Q) { ctx.beginPath(); ctx.arc(sx(h.lc), sy(h.q), 1.5, 0, 7); ctx.fill(); }
    ctx.globalAlpha = 1; ctx.fillStyle = acc;
    for (const h of H) if (h.q >= Q) { ctx.beginPath(); ctx.arc(sx(h.lc), sy(h.q), 2.6, 0, 7); ctx.fill(); }
    for (const [h, r] of [[hov, 5], [sel, 7]]) if (h) {
      ctx.strokeStyle = ink; ctx.lineWidth = 2; ctx.beginPath(); ctx.arc(sx(h.lc), sy(h.q), r, 0, 7); ctx.stroke();
    }
  }
  function nearest(ev) {
    const b = cv.getBoundingClientRect(), mx = ev.clientX - b.left, my = ev.clientY - b.top;
    let best = null, bd = 100;
    for (const h of H) { const d = (sx(h.lc) - mx) ** 2 + (sy(h.q) - my) ** 2; if (d < bd) { bd = d; best = h; } }
    return [best, mx, my];
  }
  const fac = n => { const f = []; for (let p = 2; p * p <= n; p++) if (n % p === 0) { let e = 0; while (n % p === 0) { n /= p; e++; } f.push([p, e]); } if (n > 1) f.push([n, 1]); return f; };
  const fmt = n => n === 1 ? "1" : fac(n).map(([p, e]) => e > 1 ? `${p}<sup>${e}</sup>` : `${p}`).join("·");
  const nf = n => n.toLocaleString(T.locale);
  function show(h, push = true) {
    sel = h; draw();
    const rank = H.filter(x => x.q > h.q).length + 1;
    out.innerHTML = `<p class="meta">${T.ntrip.replace("{i}", nf(h.i + 1)).replace("{n}", nf(H.length)).replace("{r}", nf(rank))}</p>` +
      `<p class="triplet">${nf(h.a)} + ${nf(h.b)} = ${nf(h.c)}</p>` +
      `<p class="triplet" style="font-size:1.05rem">${fmt(h.a)} + ${fmt(h.b)} = ${fmt(h.c)}</p>` +
      `<dl class="kv"><dt>rad(abc)</dt><dd>${nf(h.r)} = ${fac(h.r).map(x => x[0]).join("·")}</dd>` +
      `<dt>${T.qual}</dt><dd>${h.q.toFixed(6)}</dd><dt>c / rad(abc)</dt><dd>${(h.c / h.r).toFixed(3)}</dd>` +
      `<dt>log₁₀ c</dt><dd>${h.lc.toFixed(4)}</dd></dl>` +
      `<p class="meta">${T.link} <a href="#${h.a}+${h.b}=${h.c}">#${h.a}+${h.b}=${h.c}</a></p>`;
    if (push) history.replaceState(null, "", `#${h.a}+${h.b}=${h.c}`);
  }
  cv.addEventListener("mousemove", ev => {
    const [h, mx, my] = nearest(ev);
    if (h !== hov) { hov = h; draw(); }
    if (h) { tip.style.display = "block"; tip.textContent = `${h.a} + ${h.b} = ${h.c}  ·  q = ${h.q.toFixed(4)}`;
      tip.style.left = Math.min(mx + 12, cv.clientWidth - 260) + "px"; tip.style.top = (my - 30) + "px"; }
    else tip.style.display = "none";
  });
  cv.addEventListener("mouseleave", () => { hov = null; tip.style.display = "none"; draw(); });
  cv.addEventListener("click", ev => { const [h] = nearest(ev); if (h) show(h); });

  const qIn = document.getElementById("qseuil"), qN = document.getElementById("qn");
  const upd = () => { Q = +qIn.value; qN.textContent = T.nq.replace("{k}", nf(H.filter(h => h.q >= Q).length)).replace("{q}", Q.toFixed(2)); draw(); };
  qIn.addEventListener("input", upd);
  document.getElementById("cherche").addEventListener("change", ev => {
    const c = +ev.target.value.replace(/\D/g, ""); const m = H.filter(h => h.c === c).sort((x, y) => y.q - x.q);
    if (m.length) show(m[0]); else out.innerHTML = `<p class="meta">${T.nohit.replace("{c}", nf(c)).replace("{m}", nf(D.cmax))}</p>`;
  });
  const top = [...H].sort((x, y) => y.q - x.q).slice(0, 12);
  document.getElementById("top").innerHTML = top.map((h, k) =>
    `<tr><td class="id">${k + 1}</td><td class="id"><a href="#${h.a}+${h.b}=${h.c}">${h.a} + ${h.b} = ${h.c}</a></td><td class="id">${h.q.toFixed(4)}</td></tr>`).join("");
  function fromHash() {
    const m = location.hash.match(/^#(\d+)\+(\d+)=(\d+)$/); if (!m) return;
    const h = H.find(h => h.a == m[1] && h.b == m[2] && h.c == m[3]); if (h) show(h, false);
  }
  window.addEventListener("hashchange", fromHash);
  window.addEventListener("resize", draw);
  document.addEventListener("themechange", draw);
  upd(); fromHash();
  document.getElementById("nhits").textContent = nf(H.length);
})();
