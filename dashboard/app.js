/* Auto Trader dashboard: reads ../state/dashboard.json (written by `python -m autotrader dashboard`). */
{
const $ = (s) => document.querySelector(s);
const pct = (x, d = 1) => (x == null || isNaN(x) ? "–" : (x * 100).toFixed(d) + "%");
const num = (x, d = 2) => (x == null || isNaN(x) ? "–" : Number(x).toFixed(d));
const usd = (x) => (x == null || isNaN(x) ? "–" : Number(x).toLocaleString(undefined, { style: "currency", currency: "USD", maximumFractionDigits: 0 }));
const cls = (x) => (x > 0 ? "pos" : x < 0 ? "neg" : "");
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const css = (v) => getComputedStyle(document.body).getPropertyValue(v).trim();
let DATA = null, SEL = null;
const UI = { q: "", filter: "all", sort: "sharpe", dir: -1, page: 0 };
const PAGE = 25;
// ---- tooltip ----------------------------------------------------------------
const tip = $("#tip");
function showTip(html, x, y) { tip.innerHTML = html; tip.style.display = "block";
  const w = tip.offsetWidth; tip.style.left = Math.min(x + 14, innerWidth - w - 8) + "px"; tip.style.top = y + 14 + "px"; }
function hideTip() { tip.style.display = "none"; }

// ---- line chart with crosshair ---------------------------------------------
function lineChart(el, { dates, series, fmt = usd, band, zero }) {
  el.innerHTML = "";
  if (!dates || !dates.length) { el.innerHTML = '<div class="empty">No data yet.</div>'; return; }
  const W = el.clientWidth || 600, H = el.clientHeight || 240, m = { l: 62, r: 12, t: 8, b: 24 };
  const all = series.flatMap((s) => s.values.filter((v) => v != null));
  if (band) all.push(...band.lo, ...band.hi);
  if (zero) all.push(0);
  let lo = Math.min(...all), hi = Math.max(...all); if (lo === hi) { lo -= 1; hi += 1; }
  const pad = (hi - lo) * 0.06; lo -= pad; hi += pad;
  const n = dates.length;
  const x = (i) => m.l + (i / Math.max(n - 1, 1)) * (W - m.l - m.r);
  const y = (v) => m.t + (1 - (v - lo) / (hi - lo)) * (H - m.t - m.b);
  const ns = "http://www.w3.org/2000/svg";
  const svg = document.createElementNS(ns, "svg"); svg.setAttribute("viewBox", `0 0 ${W} ${H}`);
  let g = `<g class="axis">`;
  for (let k = 0; k <= 4; k++) { const v = lo + (k / 4) * (hi - lo);
    g += `<line class="gridline" x1="${m.l}" x2="${W - m.r}" y1="${y(v)}" y2="${y(v)}"/><text x="${m.l - 8}" y="${y(v) + 4}" text-anchor="end">${fmt(v)}</text>`; }
  const ticks = Math.min(6, n);
  for (let k = 0; k < ticks; k++) { const i = Math.round((k / Math.max(ticks - 1, 1)) * (n - 1));
    g += `<text x="${x(i)}" y="${H - 6}" text-anchor="${k === 0 ? "start" : k === ticks - 1 ? "end" : "middle"}">${String(dates[i]).slice(0, 7)}</text>`; }
  g += `</g>`;
  if (band) {
    const pts = band.hi.map((v, i) => `${x(i * (n - 1) / (band.hi.length - 1))},${y(v)}`).join(" ") + " " +
      band.lo.map((v, i) => `${x(i * (n - 1) / (band.lo.length - 1))},${y(v)}`).reverse().join(" ");
    g += `<polygon points="${pts}" fill="${css("--fan")}"/>`;
  }
  if (zero && lo < 0 && hi > 0) g += `<line x1="${m.l}" x2="${W - m.r}" y1="${y(0)}" y2="${y(0)}" stroke="${css("--text-secondary")}" stroke-width="1"/>`;
  for (const s of series) {
    const step = (n - 1) / Math.max(s.values.length - 1, 1);
    const d = s.values.map((v, i) => (v == null ? null : `${x(i * step)},${y(v)}`)).filter(Boolean).join(" L");
    g += `<path d="M${d}" fill="none" stroke="${s.color}" stroke-width="2" ${s.dash ? 'stroke-dasharray="4 3"' : ""} stroke-linejoin="round"/>`;
  }
  g += `<line id="xh" y1="${m.t}" y2="${H - m.b}" stroke="${css("--text-secondary")}" stroke-width="1" visibility="hidden"/>`;
  g += `<rect x="${m.l}" y="${m.t}" width="${W - m.l - m.r}" height="${H - m.t - m.b}" fill="transparent"/>`;
  svg.innerHTML = g; el.appendChild(svg);
  const xh = svg.querySelector("#xh");
  svg.addEventListener("mousemove", (e) => {
    const r = svg.getBoundingClientRect(); const px = (e.clientX - r.left) * (W / r.width);
    const i = Math.max(0, Math.min(n - 1, Math.round(((px - m.l) / (W - m.l - m.r)) * (n - 1))));
    xh.setAttribute("x1", x(i)); xh.setAttribute("x2", x(i)); xh.setAttribute("visibility", "visible");
    const rows = series.map((s) => { const j = Math.round(i * (s.values.length - 1) / Math.max(n - 1, 1));
      return `<div><i style="display:inline-block;width:10px;height:2px;background:${s.color};vertical-align:middle;margin-right:5px"></i>${esc(s.name)}: <b>${fmt(s.values[j])}</b></div>`; }).join("");
    showTip(`<div class="muted">${esc(dates[i])}</div>${rows}`, e.clientX, e.clientY);
  });
  svg.addEventListener("mouseleave", () => { xh.setAttribute("visibility", "hidden"); hideTip(); });
}
function legend(items) { return `<div class="legend">${items.map(([n, c, dash]) =>
  `<span><i style="background:${dash ? "repeating-linear-gradient(90deg," + c + " 0 4px,transparent 4px 7px)" : c}"></i>${esc(n)}</span>`).join("")}</div>`; }

// ---- table helper -----------------------------------------------------------
function table(cols, rows, empty = "Nothing yet.") {
  if (!rows.length) return `<div class="empty">${empty}</div>`;
  return `<table><thead><tr>${cols.map((c) => `<th class="${c.num ? "num" : ""}">${c.h}</th>`).join("")}</tr></thead><tbody>` +
    rows.map((r) => `<tr>${cols.map((c) => `<td class="${c.num ? "num" : ""} ${c.cls ? c.cls(r) : ""}">${c.f(r)}</td>`).join("")}</tr>`).join("") + `</tbody></table>`;
}
const badge = (ok, label) => ok === undefined ? `<span class="badge">○ ${label}</span>`
  : `<span class="badge ${ok ? "good" : "bad"}">${ok ? "✓" : "✕"} ${label}</span>`;

// ---- strategy detail (modal, deep-linkable via #strategy=<name>) ------------
const TESTS = [["backtest", "Backtest"], ["monte_carlo", "Monte Carlo"], ["black_day", "Black-day"], ["forward", "Forward test"]];
const reasonsFor = (s, label) => (s.reasons || []).filter((r) => r.startsWith(label + ":")).map((r) => r.slice(label.length + 1).trim());
function testState(s, k) {
  if (k === "forward") {
    if (s.stage === "approved") return true;
    if (s.stage === "forward_test") return "running";
    if (s.stage === "rejected" && s.forward?.rundown) return false;
    return undefined;
  }
  return s.tests?.[k];
}
const verdict = (v) => v === true ? '<span class="badge good">✓ Passed</span>' : v === false ? '<span class="badge bad">✕ Failed</span>'
  : v === "running" ? '<span class="badge warn">● Running</span>' : '<span class="badge">○ Not reached</span>';
const okCell = (v) => v === undefined || v === null || Number.isNaN(v) ? "" : v ? '<span class="pos">✓ pass</span>' : '<span class="neg">✕ fail</span>';
const rule = { h: "", f: (r) => okCell(r[3]) };
const kv = [{ h: "Metric", f: (r) => r[0] }, { h: "Result", num: 1, f: (r) => r[1] }, { h: "Pass rule", num: 1, f: (r) => r[2] || "" }, rule];

function openStrategy(name) { SEL = name; try { history.replaceState(null, "", name ? "#strategy=" + encodeURIComponent(name) : location.pathname + location.search); } catch (e) {} renderDetail(); if (!name) markSel(); }
addEventListener("keydown", (e) => {
  if (!SEL) return;
  if (e.key === "Escape") openStrategy(null);
  if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
    const L = DATA.strategies, i = L.findIndex((x) => x.name === SEL);
    openStrategy(L[(i + (e.key === "ArrowRight" ? 1 : L.length - 1)) % L.length].name);
  }
});

// dashboard.json only summarises most rejected strategies; their full results live in details/<name>.json
const DETAIL = new Map();  // name -> "loading" | "missing" | full entry
const detailUrl = (name) => SRC.replace(/dashboard\.json$/, "details/" + name.replace(/[^A-Za-z0-9_-]/g, "") + ".json");
function withDetail(s) {
  if (!s.details) return s;
  const d = DETAIL.get(s.name);
  if (d && typeof d === "object") return { ...s, ...d, details: false };
  if (!d) {
    DETAIL.set(s.name, "loading");
    (window.DASHBOARD_DATA ? Promise.reject(new Error("snapshot")) : load(detailUrl(s.name)))
      .then((full) => { DETAIL.set(s.name, full && full.name ? full : "missing"); })
      .catch(() => DETAIL.set(s.name, "missing"))
      .finally(() => { if (SEL === s.name) renderDetail(); });
  }
  return s;
}

function renderDetail() {
  const el = $("#detail"), s0 = DATA.strategies.find((x) => x.name === SEL);
  if (!s0) { el.classList.add("hidden"); document.body.classList.remove("modal-open"); return; }
  const s = withDetail(s0), dstate = s.details ? DETAIL.get(s.name) : null;
  el.classList.remove("hidden"); document.body.classList.add("modal-open");
  const b = s.backtest || {}, mc = s.monte_carlo || {}, bd = s.black_day || {}, th = DATA.config.thresholds, fw = s.forward || {}, lv = s.live || fw.live || {};
  const c1 = css("--series-1"), cb = css("--bench"), m = s.meta || {};
  const L = DATA.strategies, i = L.findIndex((x) => x.name === s.name);
  const tile = ([k, label]) => {
    const v = testState(s, k), lbl = { backtest: "Backtest", monte_carlo: "Monte Carlo", black_day: "Black day", forward: "Forward" }[k];
    const key = k === "backtest" ? `Sharpe ${num(b.sharpe)} · DD ${pct(b.max_drawdown)}`
      : k === "monte_carlo" ? `${pct(mc.profitable_pct, 0)} profitable · ${pct(mc.within_dd_pct, 0)} in DD limit`
      : k === "black_day" ? `${(bd.events || []).filter((e) => e.covered).length} crash events checked`
      : fw.start ? `${esc(fw.start)} → ${esc(fw.end)}` : "2 months on paper (3-day check, 3-week review) after passing the first three";
    const why = k === "forward" ? (v === false ? (s.reasons || []).filter((r) => !/^(Backtest|Monte Carlo|Black day):/.test(r)) : []) : reasonsFor(s, lbl);
    return `<a class="ttile ${v === true ? "ok" : v === false ? "ko" : ""}" href="#sec-${k}"><div class="row"><b>${label}</b>${verdict(v)}</div>
      <div class="muted">${key}</div>${why.length ? `<ul class="reasons">${why.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>` : ""}</a>`;
  };
  const bdRow = (r) => r.covered && !(-r.worst_day > th.black_day.max_single_day_loss || -r.window_return > th.black_day.max_window_loss);
  const fwRules = th.forward || {};
  el.innerHTML = `<div class="modal" role="dialog" aria-modal="true" aria-label="${esc(s.name)} results">
    <div class="mhead"><button class="btn" id="d-prev" aria-label="Previous strategy">‹</button><button class="btn" id="d-next" aria-label="Next strategy">›</button>
      <h2>${esc(s.name)}</h2><span class="badge">${esc(s.stage.replace("_", " "))}</span><span class="muted">${esc(s.status)}</span>
      <div class="spacer"></div><span class="muted">${i + 1} of ${L.length}</span><button class="btn" id="close">Close ✕</button></div>
    <div class="mbody">
    <p>${esc(m.description)}</p>
    <div class="muted">Source: ${esc(m.source)}${(s.research || []).map((r) => r.url ? ` · <a href="${esc(r.url)}" target="_blank" rel="noopener">read the paper</a>` : "").join("")}
      · Trades ${esc((m.symbols || []).join(", "))}${s.tested_at ? " · Last tested " + esc(s.tested_at.slice(0, 16).replace("T", " ")) : ""}</div>
    ${dstate === "loading" ? '<div class="empty">Loading the full backtest, Monte Carlo and black-day results…</div>'
      : dstate === "missing" ? '<div class="empty">This copy of the dashboard only has the summary numbers for this strategy. The live dashboard (or <code>python -m autotrader serve</code>) shows its full charts.</div>' : ""}
    <div class="tiles">${TESTS.map(tile).join("")}</div>

    <section id="sec-backtest"><h3 class="sec">1 · Backtest ${verdict(testState(s, "backtest"))}</h3>
    <div class="dgrid">
      <div><h4>Equity vs SPY ($${DATA.config.capital.toLocaleString()} start, after costs)</h4>${legend([["Strategy", c1], ["SPY buy & hold", cb, 1]])}<div id="d-eq" class="chart"></div>
        <h4>Drawdown</h4><div id="d-dd" class="chart small"></div></div>
      <div><h4>Numbers vs pass rules</h4>${table(kv, [
        ["Total return", pct(b.total_return), "> " + pct(th.backtest.min_total_return, 0), b.total_return > th.backtest.min_total_return],
        ...(s.market ? [[`${esc(s.market.benchmark)} buy & hold, same dates`, pct(s.market.bench_total_return), "strategy must beat it", s.market.beats],
          [`Yearly return vs ${esc(s.market.benchmark)}`, `${pct(s.market.cagr)} vs ${pct(s.market.bench_cagr)}`, "", s.market.excess_cagr > 0]] : []),
        ["CAGR", pct(b.cagr)], ["Sharpe", num(b.sharpe), "≥ " + th.backtest.min_sharpe, b.sharpe >= th.backtest.min_sharpe],
        ["Sortino", num(b.sortino)], ["Volatility", pct(b.volatility)],
        ["Max drawdown", pct(b.max_drawdown), "≤ " + pct(th.backtest.max_drawdown, 0), -b.max_drawdown <= th.backtest.max_drawdown],
        ["Trades", b.trades ?? "–", "≥ " + th.backtest.min_trades, b.trades >= th.backtest.min_trades],
        ["Win rate", pct(b.win_rate)], ["Avg trade", pct(b.avg_trade, 2)], ["Profit factor", num(b.profit_factor)], ["Avg hold", num(b.avg_hold_days, 1) + " days"],
        ["Best / worst day", pct(b.best_day) + " / " + pct(b.worst_day)], ["Years tested", b.years ?? "–"],
        ["Deflated Sharpe (luck-adjusted)", s.dsr == null ? "–" : num(s.dsr) + (s.luck_flag ? " ⚠ luck warning" : "")]])}</div>
      <div><h4>Returns by year</h4>${yearBars(s.yearly || {})}</div>
      <div><h4>By market regime (the combiner uses this)</h4>${table([{ h: "Regime", f: (r) => r[0].replace("_", " · ") }, { h: "Days", num: 1, f: (r) => r[1].days },
        { h: "Sharpe", num: 1, f: (r) => num(r[1].sharpe), cls: (r) => cls(r[1].sharpe) }, { h: "Ann. return", num: 1, f: (r) => pct(r[1].ann_return), cls: (r) => cls(r[1].ann_return) }], Object.entries(s.regime_perf || {}))}</div>
    </div>
    <details><summary>Last ${(s.trades_recent || []).length} backtest trades</summary>${table([{ h: "Symbol", f: (r) => esc(r.symbol) }, { h: "Side", f: (r) => esc(r.side || "") }, { h: "Entry", f: (r) => esc(r.entry) }, { h: "Exit", f: (r) => esc(r.exit) },
        { h: "Days", num: 1, f: (r) => r.days }, { h: "Return", num: 1, f: (r) => pct(r.return, 2), cls: (r) => cls(r.return) }], (s.trades_recent || []).slice().reverse())}</details>
    </section>

    <section id="sec-monte_carlo"><h3 class="sec">2 · Monte Carlo ${verdict(testState(s, "monte_carlo"))}</h3>
    <div class="dgrid">
      <div><h4>${mc.simulations || 0} reshuffled histories (5–95% band, median)</h4>${legend([["Median path", c1], ["5–95% range", css("--fan2")]])}<div id="d-mc" class="chart"></div></div>
      <div><h4>Results vs pass rules</h4>${table(kv, [
        ["Runs ending profitable", pct(mc.profitable_pct, 1), "≥ " + pct(th.monte_carlo.min_profitable_pct, 0), mc.profitable_pct == null ? undefined : mc.profitable_pct >= th.monte_carlo.min_profitable_pct],
        ["Runs within " + pct(th.monte_carlo.max_drawdown, 0) + " drawdown", pct(mc.within_dd_pct, 1), "≥ " + pct(th.monte_carlo.min_within_dd_pct, 0), mc.within_dd_pct == null ? undefined : mc.within_dd_pct >= th.monte_carlo.min_within_dd_pct],
        ["Total return, bad case (5th pct)", pct(mc.return_p5, 0)], ["Total return, median", pct(mc.return_p50, 0)], ["Total return, good case (95th pct)", pct(mc.return_p95, 0)],
        ["Drawdown, median run", pct(mc.dd_p50)], ["Drawdown, 1-in-20 bad run", pct(mc.dd_p95)], ["Drawdown, shuffled trade order (95th)", pct(mc.trade_shuffle_dd_p95)]])}
        <p class="muted">Each run rebuilds a fake history by sampling ${esc(String(th.monte_carlo.block_size ?? 5))}-day blocks of the real daily returns, to see how much of the result was luck of the order.</p></div>
    </div></section>

    <section id="sec-black_day"><h3 class="sec">3 · Black-day crash test ${verdict(testState(s, "black_day"))}</h3>
    <p class="muted">Rule: no single day worse than −${pct(th.black_day.max_single_day_loss, 0)} and no event worse than −${pct(th.black_day.max_window_loss, 0)} in total.</p>
    <div class="dgrid"><div>${table([{ h: "Crash event", f: (r) => `${esc(r.name)}<div class="muted">${esc(r.start)} → ${esc(r.end)}</div>` },
        { h: "Worst day", num: 1, f: (r) => r.covered ? pct(r.worst_day, 2) : "no data", cls: (r) => -r.worst_day > th.black_day.max_single_day_loss ? "neg" : "" },
        { h: "Whole event", num: 1, f: (r) => r.covered ? pct(r.window_return, 2) : "", cls: (r) => -r.window_return > th.black_day.max_window_loss ? "neg" : r.window_return > 0 ? "pos" : "" },
        { h: "", f: (r) => r.covered ? okCell(bdRow(r)) : "" }], bd.events || [], "Runs after the first backtest.")}</div>
      <div><h4>Worst days in the whole backtest</h4>${table([{ h: "Date", f: (r) => esc(r.date) }, { h: "Return", num: 1, f: (r) => pct(r.return, 2), cls: (r) => cls(r.return) }], bd.worst_days || [])}</div></div>
    </section>

    <section id="sec-forward"><h3 class="sec">4 · Forward test on paper ${verdict(testState(s, "forward"))}</h3>
    ${fw.start ? `<div class="dgrid"><div>${table(kv, [
        ["Period", `${esc(fw.start)} → ${esc(fw.end)}`], ["Trading days", lv.days ?? 0],
        ["Return", pct(lv.return, 2), fw.expected_return != null ? "expected " + pct(fw.expected_return, 2) : ""],
        ["Max drawdown", pct(lv.max_drawdown, 2), "≤ " + pct(fwRules.max_drawdown, 0), lv.days ? -lv.max_drawdown <= fwRules.max_drawdown : undefined],
        ["Worst day", pct(lv.worst_day, 2), "≤ " + pct(fwRules.max_daily_loss, 0), lv.days ? -lv.worst_day <= fwRules.max_daily_loss : undefined],
        ["Sharpe", num(lv.sharpe)], ["Winning days", pct(lv.win_days, 0)]])}</div>
        <div>${s.live_history?.length ? `<h4>Sleeve equity</h4><div id="d-live" class="chart small"></div>` : '<div class="empty">Daily results appear after the first paper trading day.</div>'}</div></div>
        ${s.rundown ? `<details open><summary>Forward-test rundown</summary><pre class="md">${esc(s.rundown)}</pre></details>` : ""}`
      : `<div class="empty">${s.stage === "rejected" ? "Not reached: it failed an earlier test, so it never traded on paper." : "Starts once the backtest, Monte Carlo and black-day tests all pass."}</div>`}
    </section>

    <section><h3 class="sec">History</h3>${table([{ h: "When", f: (r) => esc((r.at || "").slice(0, 16).replace("T", " ")) }, { h: "What happened", f: (r) => esc(r.event) }], (s.history || []).slice().reverse())}</section>
    ${s.code ? `<section><details><summary>Strategy code (${esc(s.file)})</summary><pre class="code">${esc(s.code)}</pre></details></section>`
      : s.file ? `<section><p class="muted">Strategy code: ${esc(s.file)}</p></section>` : ""}
    </div></div>`;
  el.onclick = (e) => { if (e.target === el) openStrategy(null); };
  $("#close").onclick = () => openStrategy(null);
  $("#d-prev").onclick = () => openStrategy(L[(i + L.length - 1) % L.length].name);
  $("#d-next").onclick = () => openStrategy(L[(i + 1) % L.length].name);
  el.querySelectorAll('a.ttile').forEach((a) => (a.onclick = (e) => { e.preventDefault(); el.querySelector(a.getAttribute("href")).scrollIntoView({ behavior: "smooth" }); }));
  const eq = s.equity || {};
  lineChart($("#d-eq"), { dates: eq.dates, series: [{ name: "Strategy", values: eq.values || [], color: c1 }, ...(eq.benchmark ? [{ name: "SPY", values: eq.benchmark, color: cb, dash: 1 }] : [])] });
  lineChart($("#d-dd"), { dates: eq.dates, series: [{ name: "Drawdown", values: eq.drawdown || [], color: c1 }], fmt: (v) => pct(v, 0), zero: 1 });
  if (mc.fan) { const cap = DATA.config.capital, f = mc.fan, sc = (a) => a.map((v) => v * cap);
    lineChart($("#d-mc"), { dates: f.p50.map((_, j) => "step " + j), series: [{ name: "Median", values: sc(f.p50), color: c1 }], band: { lo: sc(f.p5), hi: sc(f.p95) } });
  } else $("#d-mc").innerHTML = mc.profitable_pct != null
    ? '<div class="empty">The 1,000 runs were done (numbers on the right), but this test (Dec 9, 01:45-02:30 UTC) saved no chart. Charts are saved again from the next test.</div>'
    : '<div class="empty">Runs after the first backtest.</div>';
  if (s.live_history?.length) lineChart($("#d-live"), { dates: s.live_history.map((h) => h.date), series: [{ name: "Sleeve equity", values: s.live_history.map((h) => h.equity), color: c1 }] });
}

function yearBars(y) {
  const rows = Object.entries(y); if (!rows.length) return '<div class="empty">No data yet.</div>';
  const mx = Math.max(...rows.map(([, v]) => Math.abs(v)), 1e-9);
  return `<div class="ybars">${rows.map(([yr, v]) => `<div class="yb"><span>${esc(yr)}</span><div class="track"><div class="bar ${v < 0 ? "n" : "p"}" style="width:${(Math.abs(v) / mx) * 50}%;${v < 0 ? "right:50%" : "left:50%"}"></div></div><span class="num ${cls(v)}">${pct(v)}</span></div>`).join("")}</div>`;
}

// ---- derived facts --------------------------------------------------------
const passedAll = (s) => !!(s.tests && s.tests.backtest && s.tests.monte_carlo && s.tests.black_day);
const isWaiting = (s) => s.stage === "candidates" && passedAll(s);
const tested = (s) => !!(s.tested_at || (s.tests && Object.keys(s.tests).length));
const FILTERS = [
  ["all", "All", () => true], ["passed", "Passed tests", passedAll], ["paper", "On paper", (s) => s.stage === "forward_test"],
  ["approved", "Approved", (s) => s.stage === "approved"], ["waiting", "Waiting", isWaiting],
  ["rejected", "Rejected", (s) => s.stage === "rejected"], ["queued", "Not tested yet", (s) => !tested(s)]];
const stagePill = (s) => s.stage === "forward_test" ? '<span class="pill fwd">On paper</span>' : s.stage === "approved" ? '<span class="pill ok">Approved</span>'
  : isWaiting(s) ? '<span class="pill wait">Waiting</span>' : s.stage === "rejected" ? '<span class="pill rej">Rejected</span>' : '<span class="pill">Queued</span>';
const dot = (v, l) => v === true ? `<span class="d ok" title="${l}: passed">✓</span>` : v === false ? `<span class="d ko" title="${l}: failed">✕</span>`
  : v === "running" ? `<span class="d run" title="${l}: running">●</span>` : `<span class="d" title="${l}: not reached">·</span>`;

function markSel() { document.querySelectorAll("[data-name]").forEach((e) => e.classList.toggle("sel", e.dataset.name === SEL)); }

// ---- render ---------------------------------------------------------------
function render() {
  const d = DATA, acct = d.account?.account || {}, kill = d.kill || {}, mt = d.multiple_testing || {};
  const S = d.strategies || [];
  const reg = d.account?.regime?.regime || "unknown";
  const sim = acct.simulated !== false;
  $("#chips").innerHTML = [
    `<span class="chip ${d.config.paper ? "" : "bad"}"><i></i>${d.config.paper ? "Paper trading" : "LIVE trading"}</span>`,
    kill.killed ? `<span class="chip bad"><i></i>Kill switch on</span>` : "",
    sim ? `<span class="chip warn"><i></i>Simulated: no Alpaca keys</span>` : "",
    `<span class="chip"><i></i>Market: ${esc(reg.replace("_", ", "))}</span>`].join("");
  $("#updated").textContent = "Updated " + new Date(d.generated).toLocaleString([], { dateStyle: "medium", timeStyle: "short" });

  const T = S.filter(tested), nT = T.length;
  const nBT = T.filter((s) => s.tests?.backtest).length;
  const nMC = T.filter((s) => s.tests?.backtest && s.tests?.monte_carlo).length;
  const P = S.filter(passedAll), nP = P.length;
  const fwd = S.filter((s) => s.stage === "forward_test"), appr = S.filter((s) => s.stage === "approved");
  const everPaper = S.filter((s) => s.forward?.start).length;
  const luck = P.filter((s) => s.luck_flag).length;
  const goal = 10;

  $("#finding").textContent = appr.length ? `${appr.length} ${appr.length === 1 ? "strategy is" : "strategies are"} approved and trading together`
    : fwd.length ? `${fwd.length} ${fwd.length === 1 ? "strategy is" : "strategies are"} now trading on paper`
    : nP ? `${nP} ${nP === 1 ? "strategy has" : "strategies have"} passed and are waiting to trade` : `No strategy has passed every test yet`;
  $("#finding-sub").textContent = `${nP.toLocaleString()} of ${nT.toLocaleString()} tested strategies passed the backtest, Monte Carlo and crash-day tests` +
    (luck ? `, and ${luck} of those carry a luck warning.` : ".") + (sim ? " Orders are simulated until Alpaca keys are added." : "");
  $("#goal-n").textContent = nP >= goal ? `${nP} passed, goal reached` : `${nP} / ${goal}`;
  $("#goal-bar").style.width = Math.min(100, (nP / goal) * 100) + "%";
  const day = acct.equity && acct.last_equity ? acct.equity / acct.last_equity - 1 : null;
  $("#kpis").innerHTML = [
    ["Account", usd(acct.equity), sim ? "simulated" : `today ${pct(day, 2)}`],
    ["Tested", nT.toLocaleString(), `${(d.backlog?.queued ?? 0).toLocaleString()} in the queue`],
    ["Pass rate", nT ? pct(nP / nT, 1) : "–", "all three tests"],
    ["Luck bar", mt.sharpe_needed_to_beat_luck != null ? num(mt.sharpe_needed_to_beat_luck) : "–", "Sharpe luck alone can reach"],
  ].map(([l, v, s]) => `<div class="kpi"><div class="l">${l}</div><div class="v">${v}</div><div class="s">${s}</div></div>`).join("");

  const rows = [["Tested", "backtested on 15+ years", nT], ["Backtest", "Sharpe ≥ 1, drawdown ≤ 20%, ≥ 100 trades, beats SPY", nBT],
    ["Monte Carlo", "1,000 reshuffled histories", nMC], ["Crash days", "2015 to 2025 shocks", nP],
    ["Paper trading", "3-day, 3-week, 2-month checks", everPaper], ["Approved", "used by the combiner", appr.length]];
  const base = Math.sqrt(Math.max(nT, 1));
  $("#funnel").innerHTML = rows.map(([l, s, n], i) => `<div class="frow ${i === rows.length - 1 ? "final" : ""}"><div class="lab">${l}<small>${s}</small></div>
    <div class="bar"><div style="width:${n ? Math.max(1.5, (Math.sqrt(n) / base) * 100) : 0}%"></div></div><div class="n">${n.toLocaleString()}</div></div>`).join("") +
    `<div class="funnel-note">Bar lengths use a square-root scale so the small counts stay visible.</div>`;

  renderForward(fwd.concat(appr), S.filter(isWaiting));
  renderScatter(T);
  renderNetwork(d);
  renderExplorer();
  renderAccount(d, acct, sim);
  renderResearch(d);
  renderDetail();
}

function renderForward(list, waiting) {
  const now = new Date();
  $("#forward").innerHTML = list.length ? list.map((s) => {
    const fw = s.forward || {}, lv = s.live || fw.live || {}, cps = fw.checkpoints || {};
    const days = fw.start ? Math.max(0, (now - new Date(fw.start + "T00:00:00")) / 864e5) : 0;
    const step = (k, lbl, len) => { const c = cps[k]; const p = c ? 100 : Math.min(100, (days / len) * 100);
      return `<div class="step ${c ? (c.passed ? "ok" : "ko") : ""}"><div class="t"><div style="width:${p}%"></div></div>${lbl}${c ? (c.passed ? " ✓" : " ✕") : ""}</div>`; };
    return `<button class="fcard" data-name="${esc(s.name)}" type="button">
      <div><div class="nm">${esc(s.name)}</div><div class="idea">${esc(s.meta?.description || "")}</div></div>
      <div class="fstats"><div><div class="l">Paper return</div><div class="v ${cls(lv.return)}">${lv.days ? pct(lv.return, 2) : "–"}</div></div>
        <div><div class="l">Backtest Sharpe</div><div class="v">${num(s.backtest?.sharpe)}</div></div>
        <div><div class="l">Yearly vs SPY</div><div class="v ${s.market ? cls(s.market.excess_cagr) : ""}">${s.market ? (s.market.excess_cagr > 0 ? "+" : "") + pct(s.market.excess_cagr) : "–"}</div></div>
        <div><div class="l">Day</div><div class="v">${Math.floor(days)}</div></div></div>
      <div class="steps">${step("day3", "3 days", 3)}${step("week3", "3 weeks", 21)}${step("month2", "2 months", 60)}</div>
      ${s.luck_flag ? '<span class="flag">▲ Luck warning: this Sharpe is within what luck can produce</span>' : ""}</button>`;
  }).join("") : '<div class="empty">Nothing is on paper yet. A strategy starts here as soon as it passes the backtest, Monte Carlo and crash-day tests.</div>';
  $("#waiting").innerHTML = waiting.length ? `<details class="wait"><summary>${waiting.length} more passed and are waiting for a free slot</summary>
    <div class="scroll">${table([{ h: "Strategy", f: (s) => `<span class="sname">${esc(s.name)}</span>` }, { h: "Sharpe", num: 1, f: (s) => num(s.backtest?.sharpe) },
      { h: "CAGR", num: 1, f: (s) => pct(s.backtest?.cagr) }, { h: "Max DD", num: 1, f: (s) => pct(s.backtest?.max_drawdown) },
      { h: "Why waiting", f: (s) => `<span class="reason">${esc(s.status || "")}</span>` }], waiting, "")}</div></details>` : "";
  $("#forward").querySelectorAll(".fcard").forEach((b) => (b.onclick = () => openStrategy(b.dataset.name)));
  bindRows($("#waiting"), waiting);
}

// ---- scatter: Sharpe x drawdown for every backtest ------------------------------
function renderScatter(T) {
  const el = $("#scatter"), th = DATA.config.thresholds.backtest;
  const pts = T.filter((s) => s.backtest && s.backtest.sharpe != null && s.backtest.max_drawdown != null);
  const cPass = css("--dot-pass"), cLuck = css("--dot-luck"), cDot = css("--dot");
  $("#sc-legend").innerHTML = `<span><i class="dot" style="background:${cDot}"></i>Failed (${pts.filter((s) => !passedAll(s)).length})</span>` +
    `<span><i class="dot" style="background:${cPass}"></i>Passed (${pts.filter((s) => passedAll(s) && !s.luck_flag).length})</span>` +
    `<span><i class="dot" style="background:${cLuck}"></i>Passed with luck warning (${pts.filter((s) => passedAll(s) && s.luck_flag).length})</span>` +
    `<span><i class="dot" style="background:${css("--zone")};border:1px solid ${css("--accent")}"></i>Pass zone</span>`;
  if (!pts.length) { el.innerHTML = '<div class="empty">Shows up after the first batch is tested.</div>'; return; }
  const W = el.clientWidth || 800, H = el.clientHeight || 420, narrow = W < 520, m = { l: 46, r: 14, t: 10, b: 40 };
  const xMax = 0.6, yMin = -1, yMax = 2;
  const X = (dd) => m.l + Math.min(Math.abs(dd), xMax) / xMax * (W - m.l - m.r);
  const Y = (sh) => m.t + (1 - (Math.max(yMin, Math.min(yMax, sh)) - yMin) / (yMax - yMin)) * (H - m.t - m.b);
  let g = `<rect x="${X(0)}" y="${Y(yMax)}" width="${X(th.max_drawdown) - X(0)}" height="${Y(th.min_sharpe) - Y(yMax)}" fill="${css("--zone")}" stroke="${css("--accent")}" stroke-dasharray="4 3"/>`;
  g += `<g class="axis">`;
  for (let v = yMin; v <= yMax; v += 0.5) g += `<line class="gridline" x1="${m.l}" x2="${W - m.r}" y1="${Y(v)}" y2="${Y(v)}"/><text x="${m.l - 8}" y="${Y(v) + 4}" text-anchor="end">${v.toFixed(1)}</text>`;
  for (let v = 0; v <= xMax + 1e-9; v += narrow ? 0.2 : 0.1) g += `<text x="${X(v)}" y="${H - m.b + 18}" text-anchor="middle">${Math.round(v * 100)}%</text>`;
  g += `<text x="${(W + m.l) / 2}" y="${H - 4}" text-anchor="middle">Worst drawdown in the backtest (60%+ shown at the edge)</text>`;
  g += `<text transform="translate(12 ${(H - m.b) / 2}) rotate(-90)" text-anchor="middle">Sharpe ratio</text></g>`;
  const order = pts.slice().sort((a, b) => passedAll(a) - passedAll(b));
  g += order.map((s) => { const p = passedAll(s); const c = p ? (s.luck_flag ? cLuck : cPass) : cDot;
    return `<circle cx="${X(s.backtest.max_drawdown).toFixed(1)}" cy="${Y(s.backtest.sharpe).toFixed(1)}" r="${p ? 5.5 : 3.5}" fill="${c}" ${p ? `stroke="${css("--bg")}" stroke-width="2"` : 'fill-opacity=".85"'}/>`; }).join("");
  g += `<circle id="sc-hl" r="9" fill="none" stroke="${css("--ink")}" stroke-width="2" visibility="hidden"/>`;
  g += `<rect x="${m.l}" y="${m.t}" width="${W - m.l - m.r}" height="${H - m.t - m.b}" fill="transparent" style="cursor:pointer"/>`;
  el.innerHTML = `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Sharpe ratio against drawdown for ${pts.length} strategies">${g}</svg>`;
  const svg = el.querySelector("svg"), hl = svg.querySelector("#sc-hl");
  const xy = pts.map((s) => [X(s.backtest.max_drawdown), Y(s.backtest.sharpe), s]);
  const near = (e) => { const r = svg.getBoundingClientRect(), px = (e.clientX - r.left) * (W / r.width), py = (e.clientY - r.top) * (H / r.height);
    let best = null, bd = 400; for (const p of xy) { const dd = (p[0] - px) ** 2 + (p[1] - py) ** 2; if (dd < bd) { bd = dd; best = p; } } return best; };
  svg.onmousemove = (e) => { const p = near(e); if (!p) { hl.setAttribute("visibility", "hidden"); hideTip(); return; }
    hl.setAttribute("cx", p[0]); hl.setAttribute("cy", p[1]); hl.setAttribute("visibility", "visible");
    const s = p[2]; showTip(`<b>${esc(s.name)}</b><div class="muted">${passedAll(s) ? "Passed all three tests" : esc((s.reasons || [])[0] || "Rejected")}</div>
      Sharpe <b>${num(s.backtest.sharpe)}</b> · drawdown <b>${pct(s.backtest.max_drawdown)}</b> · CAGR <b>${pct(s.backtest.cagr)}</b>`, e.clientX, e.clientY); };
  svg.onmouseleave = () => { hl.setAttribute("visibility", "hidden"); hideTip(); };
  svg.onclick = (e) => { const p = near(e); if (p) { hideTip(); openStrategy(p[2].name); } };
}

// ---- explorer -------------------------------------------------------------
const SORTS = { name: (s) => s.name, sharpe: (s) => s.backtest?.sharpe ?? -99, cagr: (s) => s.backtest?.cagr ?? -99,
  vs: (s) => s.market?.excess_cagr ?? -99, dd: (s) => s.backtest?.max_drawdown ?? -99, trades: (s) => s.backtest?.trades ?? -1 };
function renderExplorer() {
  const S = DATA.strategies || [];
  $("#filters").innerHTML = FILTERS.map(([k, l, f]) => `<button role="tab" aria-selected="${UI.filter === k}" data-f="${k}">${l} <span class="muted">${S.filter(f).length.toLocaleString()}</span></button>`).join("");
  $("#filters").querySelectorAll("button").forEach((b) => (b.onclick = () => { UI.filter = b.dataset.f; UI.page = 0; renderExplorer(); }));
  const f = FILTERS.find((x) => x[0] === UI.filter)[2], q = UI.q.trim().toLowerCase();
  let L = S.filter(f);
  if (q) L = L.filter((s) => (s.name + " " + (s.meta?.description || "") + " " + (s.meta?.symbols || []).join(" ")).toLowerCase().includes(q));
  const key = SORTS[UI.sort];
  L.sort((a, b) => { const x = key(a), y = key(b); return (x < y ? -1 : x > y ? 1 : 0) * UI.dir; });
  const pages = Math.max(1, Math.ceil(L.length / PAGE)); UI.page = Math.min(UI.page, pages - 1);
  const view = L.slice(UI.page * PAGE, UI.page * PAGE + PAGE);
  $("#ex-sub").textContent = `Sorted by ${{ name: "name", sharpe: "Sharpe", cagr: "yearly return", vs: "yearly return above SPY", dd: "drawdown", trades: "trade count" }[UI.sort]}. Click a column to sort and a row to see every test result.`;
  const sh = (k, l, n) => `<th class="sort ${n ? "num" : ""}" data-k="${k}" ${UI.sort === k ? `data-dir="${UI.dir < 0 ? "↓" : "↑"}"` : ""}>${l}</th>`;
  $("#explorer").innerHTML = view.length ? `<table><thead><tr>${sh("name", "Strategy")}<th>Status</th>${sh("sharpe", "Sharpe", 1)}${sh("cagr", "CAGR", 1)}${sh("vs", "vs SPY", 1)}${sh("dd", "Max DD", 1)}<th class="num hide-sm sort" data-k="trades">Trades</th><th>Tests</th><th class="hide-sm">Main reason</th></tr></thead><tbody>` +
    view.map((s) => { const b = s.backtest || {}, t = s.tests || {};
      const fwd = s.stage === "approved" ? true : s.stage === "forward_test" ? "running" : s.forward?.rundown && s.stage === "rejected" ? false : undefined;
      return `<tr class="click" tabindex="0" data-name="${esc(s.name)}"><td><div class="sname">${esc(s.name)}</div>${s.luck_flag ? '<span class="flag">▲ luck warning</span>' : ""}</td><td>${stagePill(s)}</td>
        <td class="num">${num(b.sharpe)}</td><td class="num ${cls(b.cagr)}">${pct(b.cagr)}</td><td class="num ${s.market ? cls(s.market.excess_cagr) : ""}" title="Yearly return minus SPY buy-and-hold over the same dates">${s.market ? (s.market.excess_cagr > 0 ? "+" : "") + pct(s.market.excess_cagr) : "–"}</td><td class="num">${pct(b.max_drawdown)}</td><td class="num hide-sm">${b.trades ?? "–"}</td>
        <td><span class="dots">${dot(t.backtest, "Backtest")}${dot(t.monte_carlo, "Monte Carlo")}${dot(t.black_day, "Crash days")}${dot(fwd, "Paper")}</span></td>
        <td class="hide-sm"><span class="reason">${esc(passedAll(s) ? (s.status || "") : (s.reasons || [])[0] || s.status || "")}</span></td></tr>`; }).join("") + `</tbody></table>`
    : '<div class="empty">No strategies match.</div>';
  $("#explorer").querySelectorAll("th.sort").forEach((th) => (th.onclick = () => { const k = th.dataset.k; UI.dir = UI.sort === k ? -UI.dir : k === "name" ? 1 : -1; UI.sort = k; renderExplorer(); }));
  bindRows($("#explorer"));
  $("#pager").innerHTML = L.length > PAGE ? `<span>${(UI.page * PAGE + 1).toLocaleString()}–${Math.min(L.length, UI.page * PAGE + PAGE).toLocaleString()} of ${L.length.toLocaleString()}</span>
    <button class="btn" id="pg-prev" ${UI.page ? "" : "disabled"}>Previous</button><button class="btn" id="pg-next" ${UI.page < pages - 1 ? "" : "disabled"}>Next</button>` : "";
  if ($("#pg-prev")) { $("#pg-prev").onclick = () => { UI.page--; renderExplorer(); }; $("#pg-next").onclick = () => { UI.page++; renderExplorer(); }; }
}
function bindRows(root) {
  root.querySelectorAll("tr.click, tr[data-name]").forEach((tr) => { tr.onclick = () => openStrategy(tr.dataset.name);
    tr.onkeydown = (e) => { if (e.key === "Enter") openStrategy(tr.dataset.name); }; });
  if (root.id === "waiting") root.querySelectorAll("tbody tr").forEach((tr, i) => { const n = tr.querySelector(".sname")?.textContent;
    if (n) { tr.className = "click"; tr.tabIndex = 0; tr.onclick = () => openStrategy(n); tr.onkeydown = (e) => { if (e.key === "Enter") openStrategy(n); }; } });
}

// ---- account ----------------------------------------------------------------
function renderAccount(d, acct, sim) {
  const eh = d.equity_history || [], kill = d.kill || {};
  $("#acct-sub").textContent = sim ? "Orders are simulated until ALPACA_API_KEY and ALPACA_SECRET_KEY are added as GitHub Actions secrets." : `Alpaca paper account · equity ${usd(acct.equity)}`;
  lineChart($("#acct-chart"), { dates: eh.map((e) => e.date), series: [{ name: "Equity", values: eh.map((e) => e.equity), color: css("--series-1") }] });
  if (!eh.length) $("#acct-chart").innerHTML = '<div class="empty">The equity line starts after the first trading day with Alpaca keys.</div>';
  const pos = Object.entries(d.account?.positions || {}).map(([s, p]) => ({ s, ...p }));
  $("#positions").innerHTML = table([{ h: "Symbol", f: (r) => esc(r.s) }, { h: "Qty", num: 1, f: (r) => num(r.qty, 0) },
    { h: "Value", num: 1, f: (r) => usd(r.market_value) }, { h: "Unrealized", num: 1, f: (r) => usd(r.unrealized_pl), cls: (r) => cls(r.unrealized_pl) },
    { h: "%", num: 1, f: (r) => pct(r.unrealized_plpc), cls: (r) => cls(r.unrealized_plpc) }], pos, "No open positions.");
  const al = d.account?.last_run?.allocation || {};
  const aw = Object.entries(al.weights || {});
  $("#alloc").innerHTML = (aw.length ? `<div class="ybars">${aw.map(([n, w]) => `<div class="yb"><span class="num">${pct(w, 0)}</span><div class="track" style="background:var(--grid);border-radius:3px"><div class="bar p" style="left:0;width:${w * 100}%"></div></div><span class="sname" style="font-size:12.5px">${esc(n)}</span></div>`).join("")}</div>`
    : '<div class="empty">The combiner starts splitting money once strategies are approved. Until then, each paper-tested strategy gets its own 10% slice.</div>') +
    Object.entries(al.benched || {}).map(([n, why]) => `<div class="badge bad" style="margin-top:6px">Paused ${esc(n)}: ${esc(why)}</div>`).join("");
  const rk = d.config.risk;
  $("#risk").innerHTML = table([{ h: "Rule", f: (r) => r[0] }, { h: "Setting", num: 1, f: (r) => r[1] }], [
    ["Daily loss limit (sells everything and stops)", pct(rk.daily_loss_limit_pct)], ["Most in one symbol", pct(rk.max_position_pct, 0)],
    ["Most invested in total", pct(rk.max_gross_exposure, 0)], ["Kill switch", kill.killed ? "ON: " + esc(kill.reason) : "off"],
    ["Live trading", d.config.paper ? "off (paper only)" : "ON"]]);
  $("#orders").innerHTML = table([{ h: "Time", f: (r) => esc((r.submitted_at || "").slice(0, 16).replace("T", " ")) }, { h: "Symbol", f: (r) => esc(r.symbol) },
    { h: "Side", f: (r) => esc(r.side) }, { h: "Qty", num: 1, f: (r) => num(r.qty, 0) },
    { h: "Fill", num: 1, f: (r) => (r.filled_avg_price ? "$" + num(r.filled_avg_price) : "–") }, { h: "Status", f: (r) => esc(r.status) }],
    d.account?.orders || [], "No orders yet.");
}

// ---- research -------------------------------------------------------------
function renderResearch(d) {
  const bl = d.backlog || {}, mt = d.multiple_testing || {}, names = new Set((d.strategies || []).map((s) => s.name));
  const R = (d.research || []).slice(0, 30);
  $("#rs-sub").textContent = `Newest ${R.length} of ${(d.research || []).length.toLocaleString()} logged ideas.` + (mt.trials ? ` ${mt.trials.toLocaleString()} strategies tried so far.` : "") +
    (bl.queued != null ? ` ${bl.queued.toLocaleString()} still queued.` : "");
  $("#research").innerHTML = `<div class="feed">` + table([{ h: "Date", f: (r) => esc(r.date) },
    { h: "Idea", f: (r) => `<div class="sname">${names.has(r.name) ? `<a href="#" class="sopen" data-n="${esc(r.name)}">${esc(r.name)}</a>` : esc(r.name)}</div><div class="reason" style="max-width:70ch">${esc((r.summary || "").split(" | mutation")[0])}</div>` },
    { h: "Source", f: (r) => (r.url ? `<a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.source || "link")}</a>` : `<span class="muted">${esc(r.source || "")}</span>`) },
    { h: "Outcome", f: (r) => esc(r.status || "") }], R, "The daily research run will log ideas here.") + `</div>`;
  $("#research").querySelectorAll("a.sopen").forEach((a) => (a.onclick = (e) => { e.preventDefault(); openStrategy(a.dataset.n); }));
  $("#reports").innerHTML = (d.reports || []).length ? `<h3 style="margin-top:22px">Forward-test rundowns</h3><ul>${d.reports.map((r) => `<li><a href="../reports/${encodeURIComponent(r)}">${esc(r)}</a></li>`).join("")}</ul>` : "";
}

$("#q").addEventListener("input", (e) => { UI.q = e.target.value; UI.page = 0; renderExplorer(); });
let rT = null; addEventListener("resize", () => { clearTimeout(rT); rT = setTimeout(() => DATA && render(), 150); });

const load = (u) => fetch(u, { cache: "no-store" }).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
let SRC = "../state/dashboard.json";
(window.DASHBOARD_DATA ? Promise.resolve(window.DASHBOARD_DATA) : load(SRC).catch(() => load((SRC = "dashboard.json"))))
  .then((d) => { DATA = d; const h = decodeURIComponent((location.hash.match(/strategy=([^&]+)/) || [])[1] || ""); if (h) SEL = h; render();
    // Hosted / served copies pick up new data on their own every 5 minutes (snapshots stay fixed).
    if (!window.DASHBOARD_DATA) setInterval(() => { if (document.hidden) return;
      load(SRC).then((n) => { if (n.generated !== DATA.generated) { DATA = n; DETAIL.clear(); render(); } }).catch(() => {}); }, 5 * 60 * 1000); })
  .catch((e) => { $("#finding").textContent = "Couldn't load the results"; $("#finding-sub").textContent = `state/dashboard.json didn't load (${e.message}). Run python -m autotrader pipeline first.`; });

// ---- strategy network ---------------------------------------------------------
// Force-directed map: dots = strategies (colour = kind of rule, size = Sharpe), lines = bred-from,
// blended-with, moves-together, and pairings the system just queued (animated). Positions persist
// across re-renders so the map doesn't jump when new data arrives.
const KINDS = [["regime", "Regime switch", "--k1"], ["mr", "Mean reversion", "--k2"], ["xs", "Rotation / momentum", "--k3"],
  ["trend", "Trend following", "--k4"], ["blend", "Blend of rules", "--k5"], ["cal", "Calendar", "--k6"],
  ["pairs", "Pairs", "--k7"], ["other", "Hand-written / ML", "--k0"]];
const EDGE_TYPES = [["lineage", "Bred from"], ["blend", "Blended with"], ["similar", "Moves together"], ["proposed", "Just queued"]];
const REG_LABEL = { bull_calm: "Bull, calm", bull_volatile: "Bull, volatile", bear_calm: "Bear, calm", bear_volatile: "Bear, volatile" };
const NET = { view: "strong", size: "overall", show: { lineage: true, blend: true, similar: true, proposed: true }, q: "",
  pos: new Map(), k: 1, tx: 0, ty: 0, hover: null, raf: 0, alpha: 0, key: "", nodes: [], edges: [], adj: new Map(), t0: performance.now() };
const kindOf = (n) => (KINDS.some((k) => k[0] === n.kind) ? n.kind : "other");

function netSharpe(n) {
  if (NET.size === "overall") return n.sharpe;
  const r = NET.size === "now" ? DATA.network?.regime_now : NET.size;
  return n.regime?.[r] ?? null;
}

function renderNetwork(d) {
  const net = d.network || {}, el = $("#net-fig");
  el.hidden = !(net.nodes && net.nodes.length);
  if (el.hidden) { $("#net-note").textContent = "The map appears after the next pipeline run."; renderNetProposals(net); return; }
  const strong = (n) => (n.sharpe ?? -9) >= 0.8 || n.passed || n.stage === "forward_test" || n.stage === "approved" || n.stage === "queued";
  const nStrong = net.nodes.filter(strong).length;
  $("#net-view").innerHTML = [["strong", `Strongest (${nStrong})`], ["all", `All (${net.nodes.length.toLocaleString()})`]]
    .map(([k, l]) => `<button type="button" role="tab" aria-selected="${NET.view === k}" data-v="${k}">${l}</button>`).join("");
  $("#net-view").querySelectorAll("button").forEach((b) => (b.onclick = () => { NET.view = b.dataset.v; renderNetwork(DATA); }));
  const rn = net.regime_now;
  const sizes = [["overall", "Overall Sharpe"], ...(rn ? [["now", `Sharpe in today's market (${REG_LABEL[rn] || rn})`]] : []),
    ...Object.entries(REG_LABEL).map(([k, l]) => [k, `Sharpe in ${l.toLowerCase()} markets`])];
  $("#net-size").innerHTML = sizes.map(([k, l]) => `<option value="${k}" ${NET.size === k ? "selected" : ""}>${esc(l)}</option>`).join("");
  $("#net-size").onchange = (e) => { NET.size = e.target.value; netDraw(); };
  const ecol = netEdgeStyle();
  $("#net-edges").innerHTML = EDGE_TYPES.map(([k, l]) => { const s = ecol[k];
    return `<label><input type="checkbox" data-e="${k}" ${NET.show[k] ? "checked" : ""}><i style="border-top-color:${s.c};border-top-style:${s.dash ? "dashed" : "solid"}"></i>${l}</label>`; }).join("");
  $("#net-edges").querySelectorAll("input").forEach((c) => (c.onchange = () => { NET.show[c.dataset.e] = c.checked; netDraw(); }));
  $("#net-q").oninput = (e) => { NET.q = e.target.value.trim().toLowerCase(); netDraw(); };

  // nodes + edges for this view
  let nodes = NET.view === "all" ? net.nodes : net.nodes.filter(strong);
  const ids = new Set(nodes.map((n) => n.id));
  const edges = (net.edges || []).filter((e) => ids.has(e.s) && ids.has(e.t));
  const deg = new Map(); edges.forEach((e) => { deg.set(e.s, (deg.get(e.s) || 0) + 1); deg.set(e.t, (deg.get(e.t) || 0) + 1); });
  const counts = {}; nodes.forEach((n) => (counts[kindOf(n)] = (counts[kindOf(n)] || 0) + 1));
  $("#net-legend").innerHTML = KINDS.filter(([k]) => counts[k]).map(([k, l, v]) => `<span><i class="dot" style="background:${css(v)}"></i>${l} (${counts[k]})</span>`).join("") +
    `<span><i class="dot" style="background:transparent;border:2px solid ${css("--ink")}"></i>Passed every test</span>`;
  const key = NET.view + ":" + net.generated;
  NET.nodes = nodes; NET.edges = edges; NET.adj = new Map();
  edges.forEach((e) => { (NET.adj.get(e.s) || NET.adj.set(e.s, new Set()).get(e.s)).add(e.t); (NET.adj.get(e.t) || NET.adj.set(e.t, new Set()).get(e.t)).add(e.s); });
  const ns = nodes.length, linked = edges.length;
  $("#net-note").textContent = `${ns.toLocaleString()} strategies and ${linked.toLocaleString()} links shown. ` +
    `"Moves together" means monthly returns correlate at ${num(net.settings?.similar_corr ?? 0.8, 1)} or more. ${net.note || ""} Drag to move around, use + and − to zoom, click a dot to open it.`;
  netSetup(el);
  if (key !== NET.key) { NET.key = key; netLayout(); } else netDraw();
  renderNetProposals(net);
}

function netEdgeStyle() {
  return { lineage: { c: css("--muted"), a: 0.55, w: 1 }, blend: { c: css("--k5"), a: 0.8, w: 1.6 },
    similar: { c: css("--muted"), a: 0.22, w: 1, dash: [3, 3] }, proposed: { c: css("--good"), a: 0.95, w: 2, dash: [6, 4] } };
}

function netSetup(el) {
  const cv = $("#net-canvas");
  if (!cv || cv.dataset.ready) return;
  cv.dataset.ready = "1";
  let drag = null, moved = false;
  const pt = (e) => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  cv.addEventListener("pointerdown", (e) => { NET.fit = false; drag = [...pt(e), NET.tx, NET.ty]; moved = false; cv.setPointerCapture(e.pointerId); });
  cv.addEventListener("pointermove", (e) => {
    const [x, y] = pt(e);
    if (drag) { const dx = x - drag[0], dy = y - drag[1]; if (Math.abs(dx) + Math.abs(dy) > 3) { moved = true; cv.classList.add("dragging"); }
      NET.tx = drag[2] + dx; NET.ty = drag[3] + dy; netDraw(); return; }
    const n = netPick(x, y);
    if (n !== NET.hover) { NET.hover = n; netDraw(); }
    if (n) {
      const s = netSharpe(n), links = NET.adj.get(n.id)?.size || 0;
      const reg = Object.entries(n.regime || {}).map(([k, v]) => `${REG_LABEL[k] || k} ${num(v)}`).join(" · ");
      showTip(`<b>${esc(n.id)}</b><div class="muted">${esc(KINDS.find((k) => k[0] === kindOf(n))[1])}${n.family ? " · " + esc(n.family.replace(/_/g, " ")) : ""}${n.gen ? ` · generation ${n.gen}` : ""}</div>
        Sharpe <b>${num(n.sharpe)}</b>${NET.size !== "overall" ? ` · shown <b>${num(s)}</b>` : ""} · drawdown <b>${pct(n.dd)}</b> · ${links} link${links === 1 ? "" : "s"}
        <div class="muted">${n.passed ? "Passed every test" : n.stage === "queued" ? "Queued for testing" : esc(n.stage || "")}${reg ? "<br>" + reg : ""}</div>`, e.clientX, e.clientY);
    } else hideTip();
  });
  const end = (e) => { if (drag && !moved) { const n = netPick(...pt(e)); if (n && DATA.strategies.some((s) => s.name === n.id)) { hideTip(); openStrategy(n.id); } }
    drag = null; cv.classList.remove("dragging"); };
  cv.addEventListener("pointerup", end);
  cv.addEventListener("pointerleave", () => { if (!drag) { NET.hover = null; hideTip(); netDraw(); } });
  el.querySelectorAll(".net-zoom button").forEach((b) => (b.onclick = () => {
    const z = +b.dataset.z, W = cv.clientWidth, H = cv.clientHeight;
    if (!z) { NET.fit = true; netFit(); } else { NET.fit = false; const cx = W / 2, cy = H / 2; NET.tx = cx - (cx - NET.tx) * z; NET.ty = cy - (cy - NET.ty) * z; NET.k *= z; }
    netDraw(); }));
  // only animate while the map is on screen
  NET.visible = true;
  if ("IntersectionObserver" in window) new IntersectionObserver((es) => { NET.visible = es[0].isIntersecting; if (NET.visible) netLoop(); }).observe(el);
}

function netRadius(n) { const s = netSharpe(n); return s == null ? 2.5 : 2.5 + Math.max(0, Math.min(1.6, s)) * 5; }

// world coordinates: cluster per kind on a ring, so each kind of rule forms its own island
function netLayout() {
  // each kind of rule gets its own island; islands sit on a ring spaced by their size so they don't overlap
  const present = KINDS.map((k) => k[0]).map((k) => [k, NET.nodes.filter((n) => kindOf(n) === k).length]).filter((x) => x[1]);
  const rad = present.map(([, c]) => 14 * Math.sqrt(c) + 20), circ = rad.reduce((a, r) => a + 2 * r, 0), R = present.length > 1 ? circ / (2 * Math.PI) : 0;
  NET.centers = {}; let acc = 0;
  present.forEach(([k], i) => { acc += rad[i]; const a = (acc / circ) * Math.PI * 2 - Math.PI / 2; acc += rad[i];
    NET.centers[k] = [Math.cos(a) * R * 1.15, Math.sin(a) * R * 0.95]; });
  NET.nodes.forEach((n) => { if (!NET.pos.has(n.id)) { const c = NET.centers[kindOf(n)];
    NET.pos.set(n.id, { x: c[0] + (Math.random() - 0.5) * 60, y: c[1] + (Math.random() - 0.5) * 60, vx: 0, vy: 0 }); } });
  NET.alpha = 1; NET.fit = true;
  netLoop();
}

// fit the whole map in the box (until the person pans or zooms)
function netFit() {
  const cv = $("#net-canvas"), W = cv.clientWidth, H = cv.clientHeight; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (const n of NET.nodes) { const p = NET.pos.get(n.id); if (!p) continue; x0 = Math.min(x0, p.x); y0 = Math.min(y0, p.y); x1 = Math.max(x1, p.x); y1 = Math.max(y1, p.y); }
  if (x1 <= x0) return;
  const pad = 36, k = Math.min((W - 2 * pad) / (x1 - x0 || 1), (H - 2 * pad - 14) / (y1 - y0 || 1), 3);
  NET.k = k; NET.tx = W / 2 - k * (x0 + x1) / 2; NET.ty = H / 2 + 7 - k * (y0 + y1) / 2;
}

function netTick() {
  const P = NET.pos, nodes = NET.nodes, a = NET.alpha, cell = 28, grid = new Map();
  for (const n of nodes) { const p = P.get(n.id), k = ((p.x / cell) | 0) + "," + ((p.y / cell) | 0); (grid.get(k) || grid.set(k, []).get(k)).push(p); }
  for (const n of nodes) {   // short-range repulsion (grid neighbours only, so 1,000+ dots stay fast)
    const p = P.get(n.id), gx = (p.x / cell) | 0, gy = (p.y / cell) | 0;
    for (let i = -1; i <= 1; i++) for (let j = -1; j <= 1; j++) {
      const L = grid.get((gx + i) + "," + (gy + j)); if (!L) continue;
      for (const q of L) { if (q === p) continue; let dx = p.x - q.x, dy = p.y - q.y, d2 = dx * dx + dy * dy || 0.01;
        if (d2 < cell * cell) { const f = (a * 30) / d2; p.vx += dx * f; p.vy += dy * f; } }
    }
    const c = NET.centers[kindOf(n)]; p.vx += (c[0] - p.x) * 0.012 * a; p.vy += (c[1] - p.y) * 0.012 * a;   // pull to its island
  }
  for (const e of NET.edges) {   // springs: lineage/blend pull tight, "moves together" pulls loosely
    const p = P.get(e.s), q = P.get(e.t), L = e.type === "similar" ? 60 : 30, s = e.type === "similar" ? 0.004 : 0.02;
    const dx = q.x - p.x, dy = q.y - p.y, d = Math.sqrt(dx * dx + dy * dy) || 1, f = ((d - L) / d) * s * a;
    p.vx += dx * f; p.vy += dy * f; q.vx -= dx * f; q.vy -= dy * f;
  }
  for (const n of nodes) { const p = P.get(n.id); p.vx *= 0.6; p.vy *= 0.6; p.x += Math.max(-8, Math.min(8, p.vx)); p.y += Math.max(-8, Math.min(8, p.vy)); }
  NET.alpha *= 0.985;
}

const REDUCED = matchMedia("(prefers-reduced-motion: reduce)").matches;
function netLoop() {
  if (NET.raf) return;
  if (REDUCED && NET.alpha > 0.02) { while (NET.alpha > 0.02) netTick(); if (NET.fit) netFit(); }
  const step = () => {
    NET.raf = 0;
    if (!NET.visible || !$("#net-canvas")) return;
    if (NET.alpha > 0.02) { netTick(); netTick(); }
    if (NET.fit) netFit();
    netDraw();
    const sparks = !REDUCED && NET.show.proposed && NET.edges.some((e) => e.type === "proposed");
    if (NET.alpha > 0.02 || sparks) NET.raf = requestAnimationFrame(step);
  };
  NET.raf = requestAnimationFrame(step);
}

function netPick(x, y) {   // nearest dot in screen pixels
  let best = null, bd = 1e9;
  for (const n of NET.nodes) { const p = NET.pos.get(n.id); if (!p) continue;
    const d = (p.x * NET.k + NET.tx - x) ** 2 + (p.y * NET.k + NET.ty - y) ** 2, r = Math.max(9, netRadius(n) * Math.sqrt(Math.max(0.6, Math.min(2.5, NET.k))) + 3);
    if (d < r * r && d < bd) { bd = d; best = n; } }
  return best;
}

function netDraw() {
  const cv = $("#net-canvas"); if (!cv || !NET.nodes.length) return;
  const W = cv.clientWidth, H = cv.clientHeight, dpr = window.devicePixelRatio || 1;
  if (cv.width !== Math.round(W * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  const g = cv.getContext("2d"), P = NET.pos, st = netEdgeStyle(), hv = NET.hover, nb = hv ? NET.adj.get(hv.id) || new Set() : null;
  const q = NET.q, match = (n) => q && n.id.toLowerCase().includes(q);
  g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
  g.setTransform(dpr * NET.k, 0, 0, dpr * NET.k, dpr * NET.tx, dpr * NET.ty);
  const t = (performance.now() - NET.t0) / 1000;
  for (const type of ["similar", "lineage", "blend", "proposed"]) {
    if (!NET.show[type]) continue;
    const s = st[type]; g.strokeStyle = s.c; g.lineWidth = s.w / NET.k; g.setLineDash(s.dash ? s.dash.map((v) => v / NET.k) : []);
    if (type === "proposed") g.lineDashOffset = -t * 12 / NET.k;
    for (const pass of hv ? [false, true] : [true]) {   // with a hovered dot: faint lines first, its own links on top
      g.globalAlpha = pass ? s.a : s.a * 0.12; g.beginPath();
      for (const e of NET.edges) { if (e.type !== type) continue; const p = P.get(e.s), r = P.get(e.t); if (!p || !r) continue;
        if (hv && (e.s === hv.id || e.t === hv.id) !== pass) continue;
        g.moveTo(p.x, p.y); g.lineTo(r.x, r.y); }
      g.stroke();
    }
  }
  g.setLineDash([]); g.globalAlpha = 1;
  if (NET.show.proposed && !REDUCED) {   // sparks travelling along the new pairings
    g.fillStyle = css("--good");
    for (const e of NET.edges) { if (e.type !== "proposed") continue; const p = P.get(e.s), r = P.get(e.t); if (!p || !r) continue;
      const f = (t * 0.5 + (e.s.length % 7) / 7) % 1; g.beginPath(); g.arc(p.x + (r.x - p.x) * f, p.y + (r.y - p.y) * f, 2.6 / NET.k, 0, 7); g.fill(); }
  }
  const ring = css("--ink"), bg = css("--soft");
  const order = NET.nodes.slice().sort((a, b) => (a.passed - b.passed) || ((a.sharpe ?? 0) - (b.sharpe ?? 0)));
  for (const n of order) {
    const p = P.get(n.id); if (!p) continue;
    const dim = (hv && n !== hv && !nb.has(n.id)) || (q && !match(n));
    g.globalAlpha = dim ? 0.15 : netSharpe(n) == null || netSharpe(n) < 0 ? 0.55 : 1;
    const r = netRadius(n) / NET.k * Math.sqrt(Math.max(0.6, Math.min(2.5, NET.k)));   // dots grow slower than the zoom
    g.beginPath(); g.arc(p.x, p.y, r, 0, 7); g.fillStyle = css(KINDS.find((k) => k[0] === kindOf(n))[2]); g.fill();
    g.lineWidth = 1.5 / NET.k; g.strokeStyle = bg; g.stroke();
    if (n.passed || n.stage === "forward_test" || n.stage === "approved") { g.beginPath(); g.arc(p.x, p.y, r + 2.5 / NET.k, 0, 7); g.lineWidth = 2 / NET.k; g.strokeStyle = ring; g.stroke(); }
    if (n.stage === "queued") { g.beginPath(); g.arc(p.x, p.y, r + 2.5 / NET.k, 0, 7); g.setLineDash([2 / NET.k, 2 / NET.k]); g.lineWidth = 1.5 / NET.k; g.strokeStyle = css("--good"); g.stroke(); g.setLineDash([]); }
  }
  g.globalAlpha = 1;
  // island labels (direct labels for each kind) + hovered / searched names
  g.font = `600 ${12 / NET.k}px Inter, system-ui, sans-serif`; g.textAlign = "center"; g.fillStyle = css("--muted");
  for (const [k, l] of KINDS) { const ps = NET.nodes.filter((n) => kindOf(n) === k).map((n) => P.get(n.id)).filter(Boolean); if (!ps.length) continue;
    const xs = ps.map((p) => p.x).sort((a, b) => a - b), ys = ps.map((p) => p.y).sort((a, b) => a - b);   // robust to strays
    g.fillText(l, xs[xs.length >> 1], ys[Math.floor(ys.length * 0.06)] - 12 / NET.k); }
  g.fillStyle = css("--ink"); g.font = `600 ${11.5 / NET.k}px Inter, system-ui, sans-serif`;
  const named = NET.nodes.filter((n) => n === hv || match(n)).slice(0, 12);
  for (const n of named) { const p = P.get(n.id); g.fillText(n.id, p.x, p.y - (netRadius(n) + 7) / NET.k); }
}

function renderNetProposals(net) {
  const P = net.proposals || [], names = new Set((DATA.strategies || []).map((s) => s.name));
  const link = (n) => n ? (names.has(n) ? `<a href="#" class="sopen" data-n="${esc(n)}">${esc(n)}</a>` : esc(n)) : "–";
  $("#net-props").innerHTML = table([
    { h: "Queued", f: (r) => esc(r.added || "") },
    { h: "Pairing", f: (r) => `<div class="sname">${link(r.name)}</div><div class="reason">${link(r.a)} + ${link(r.b)}</div>` },
    { h: "Correlation", num: 1, f: (r) => r.corr != null ? (r.corr > 0 ? "+" : "") + num(r.corr) : "–" },
    { h: "Expected Sharpe", num: 1, f: (r) => num(r.est_sharpe) },
    { h: "Tested Sharpe", num: 1, f: (r) => r.sharpe != null ? num(r.sharpe) : "–" },
    { h: "Status", f: (r) => esc(r.status || "") }], P.slice(0, 20), "No pairings yet. The first ones are queued after the next pipeline run.");
  $("#net-props").querySelectorAll("a.sopen").forEach((a) => (a.onclick = (e) => { e.preventDefault(); openStrategy(a.dataset.n); }));
}
}
