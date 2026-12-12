/* Auto Trader dashboard: reads ../state/dashboard.json (written by `python -m autotrader dashboard`). */
{
const $ = (s) => document.querySelector(s);
const pct = (x, d = 1) => (x == null || isNaN(x) ? "–" : (x * 100).toFixed(d) + "%");
const num = (x, d = 2) => (x == null || isNaN(x) ? "–" : Number(x).toFixed(d));
const usd = (x) => (x == null || isNaN(x) ? "–" : Number(x).toLocaleString(undefined, { style: "currency", currency: "USD", maximumFractionDigits: 0 }));
const cls = (x) => (x > 0 ? "pos" : x < 0 ? "neg" : "");
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
// colour lookups are cached: getComputedStyle per dot per frame was the main reason the map used so much CPU
const CSS = new Map();
const css = (v) => { let c = CSS.get(v); if (c === undefined) { c = getComputedStyle(document.body).getPropertyValue(v).trim(); CSS.set(v, c); } return c; };
try { matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => { CSS.clear(); if (DATA) render(); }); } catch (e) {}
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

let CMP_OPEN = false;   // the compare window uses the same overlay; a re-render (e.g. on resize) must not close it
function openStrategy(name) { SEL = name; CMP_OPEN = false; try { history.replaceState(null, "", name ? "#strategy=" + encodeURIComponent(name) : location.pathname + location.search + ($("#view-build").hidden ? "" : "#build")); } catch (e) {} renderDetail(); if (!name) markSel(); }
addEventListener("keydown", (e) => {
  if (CMP_OPEN && e.key === "Escape") { if (CMP_CLOSE) CMP_CLOSE(); return; }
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
// hosted copies group detail files (details/<shard>.json = {name: entry}); `serve` has one file per strategy
const SHARDS = new Map();   // shard id -> Promise of {name: entry}
function loadDetail(s) {
  if (window.DASHBOARD_DATA) return Promise.reject(new Error("snapshot"));
  if (!s.shard) return load(detailUrl(s.name));
  const url = SRC.replace(/dashboard\.json$/, "details/" + s.shard.replace(/[^A-Za-z0-9_-]/g, "") + ".json");
  if (!SHARDS.has(s.shard)) SHARDS.set(s.shard, load(url).catch((e) => { SHARDS.delete(s.shard); throw e; }));
  return SHARDS.get(s.shard).then((g) => g[s.name] || null);
}
// dashboard.json carries most rejected strategies as a compact table; turn the rows back into summary objects
function inflate(d) {
  const ix = d.strategy_index;
  if (ix && ix.rows) {
    const c = Object.fromEntries(ix.cols.map((k, i) => [k, i])), v = (r, k) => (c[k] === undefined ? null : r[c[k]]);
    const keep = (o) => { for (const k in o) if (o[k] === null || o[k] === undefined) delete o[k]; return o; };
    for (const r of ix.rows) {
      const t = v(r, "tests") || [], fam = v(r, "family"), reason = v(r, "reason");
      const mk = keep({ excess_cagr: v(r, "excess_cagr"), excess_total_return: v(r, "excess_total_return"), beats: v(r, "beats") });
      d.strategies.push({ name: v(r, "name"), stage: v(r, "stage"), status: ix.statuses[v(r, "status")] ?? "",
        meta: keep({ description: fam ? fam.replace(/_/g, " ") : "", symbols: v(r, "symbols") || [], timeframe: v(r, "timeframe"), family: fam }),
        tests: keep({ backtest: t[0], monte_carlo: t[1], black_day: t[2] }), reasons: reason ? [reason] : [],
        backtest: keep({ sharpe: v(r, "sharpe"), cagr: v(r, "cagr"), max_drawdown: v(r, "max_drawdown"), trades: v(r, "trades"),
          total_return: v(r, "total_return"), years: v(r, "years"), worst_day: v(r, "worst_day") }),
        monte_carlo: keep({ profitable_pct: v(r, "mc_profitable"), within_dd_pct: v(r, "mc_within_dd") }),
        black_day: v(r, "bd_passed") == null ? {} : { passed: v(r, "bd_passed") }, market: Object.keys(mk).length ? mk : null,
        dsr: v(r, "dsr"), luck_flag: !!v(r, "luck"), tested_at: v(r, "tested_at"), details: true, shard: v(r, "shard"),
        equity: {}, trades_recent: [], live_history: [], regime_perf: {}, history: [], yearly: {}, forward: null, live: null, rundown: null });
    }
    delete d.strategy_index;
  }
  const nt = d.network && d.network.node_table;
  if (nt) {
    d.network.nodes = nt.rows.map((r) => { const n = {};
      nt.cols.forEach((k, i) => { const x = r[i]; if (x == null) return;
        n[k] = nt.sub[k] && Array.isArray(x) ? Object.fromEntries(nt.sub[k].map((sk, j) => [sk, x[j]]).filter((p) => p[1] != null)) : x; });
      return n; });
    delete d.network.node_table;
  }
  return d;
}
function withDetail(s) {
  if (!s.details) return s;
  const d = DETAIL.get(s.name);
  if (d && typeof d === "object") return { ...s, ...d, details: false };
  if (!d) {
    DETAIL.set(s.name, "loading");
    loadDetail(s)
      .then((full) => { DETAIL.set(s.name, full && full.name ? full : "missing"); })
      .catch(() => DETAIL.set(s.name, "missing"))
      .finally(() => { if (SEL === s.name) renderDetail(); });
  }
  return s;
}

// Archived and MacBook ideas kept only summary numbers. replay.yml re-runs their backtest to rebuild the charts:
// once a day for the best ones, or on request from here (a GitHub issue "[backtest] <name>", like the builder).
const REPLAY_ASKED = (() => { try { return JSON.parse(localStorage.getItem("at-replay") || "{}"); } catch (e) { return {}; } })();
function replayNote(s, m, dstate) {
  if (dstate === "loading" || !s.tested_at && !s.extra && !m.where) return "";
  if (s.equity?.values?.length) return m.replayed ? `<div class="note">The charts below come from re-running this backtest on ${esc(String(m.replayed).slice(0, 10))}; the verdicts are from the original test.</div>` : "";
  if (!(m.where || s.extra || s.details || s.stage === "rejected")) return "";
  const why = m.where === "laptop" ? "It was tested on the MacBook, which keeps only the summary numbers and the verdicts."
    : m.where === "archive" ? "It was archived to keep the files small: its summary numbers were kept, the equity curve was not."
    : "Only its summary numbers were kept.";
  const repo = DATA?.config?.repo, asked = REPLAY_ASKED[s.name];
  const url = repo ? `https://github.com/${repo}/issues/new?title=${encodeURIComponent("[backtest] " + s.name)}&body=${encodeURIComponent("Re-run the full backtest of " + s.name + " so the dashboard can show its charts. Press Submit new issue; the reply here says when it's done.")}` : "";
  return `<div class="note replay">${why} ${asked && Date.now() - asked < 3 * 3600e3
    ? `You asked for its full backtest at ${new Date(asked).toLocaleTimeString([], { timeStyle: "short" })}. The charts usually show up here within 10 minutes of submitting the GitHub issue.`
    : "Re-running its backtest rebuilds every chart (about 5 to 10 minutes)."}
    ${url ? `<a class="btn sm" id="d-replay" href="${esc(url)}" target="_blank" rel="noopener">Re-run its full backtest</a>` : ""}</div>`;
}
function renderDetail() {
  const el = $("#detail"), s0 = SEL ? findStrategy(SEL) : null;
  if (!s0 && CMP_OPEN) return;
  if (!s0) { el.classList.add("hidden"); document.body.classList.remove("modal-open");
    // a strategy only the full list knows (archived / MacBook): fetch the list once, then open it
    if (SEL && !ALL.cols && !ALL.loading && !window.DASHBOARD_DATA) allLoad().catch(() => {});
    return; }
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
      <div class="spacer"></div><span class="muted">${i >= 0 ? `${i + 1} of ${L.length}` : ""}</span><button class="btn" id="d-cmp" aria-pressed="${CMP.has(s.name)}">${CMP.has(s.name) ? "✓ In compare" : "＋ Compare"}</button><button class="btn" id="close">Close ✕</button></div>
    <div class="mbody">
    <p>${esc(m.description)}</p>
    ${replayNote(s, m, dstate)}
    ${m.params ? `<div class="muted">Settings: ${esc(Object.entries(m.params).map(([k, v]) => `${k} ${typeof v === "object" ? JSON.stringify(v) : v}`).join(", "))}${m.overlays ? " · overlays " + esc([].concat(m.overlays).map((o) => typeof o === "object" ? JSON.stringify(o) : o).join(", ")) : ""}${m.parent ? " · bred from " + esc(m.parent) : ""}</div>` : ""}
    <div class="muted">Source: ${esc(m.source || (m.where === "laptop" ? "MacBook tester" : ""))}${(s.research || []).map((r) => r.url ? ` · <a href="${esc(r.url)}" target="_blank" rel="noopener">read the paper</a>` : "").join("")}
      · Trades ${esc((m.symbols || []).join(", "))}${s.tested_at ? " · Last tested " + esc(s.tested_at.slice(0, 16).replace("T", " ")) : ""}</div>
    ${dstate === "loading" ? '<div class="empty">Loading the full backtest, Monte Carlo and black-day results…</div>'
      : dstate === "missing" && !s.extra && !m.where ? '<div class="empty">This copy of the dashboard only has the summary numbers for this strategy. The live dashboard (or <code>python -m autotrader serve</code>) shows its full charts.</div>' : ""}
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
  if ($("#d-replay")) $("#d-replay").onclick = () => { REPLAY_ASKED[s.name] = Date.now(); try { localStorage.setItem("at-replay", JSON.stringify(REPLAY_ASKED)); } catch (e) {} setTimeout(renderDetail, 50); };
  $("#d-prev").onclick = () => openStrategy(L[(i + L.length - 1) % L.length].name);
  $("#d-cmp").onclick = () => { cmpToggle(s.name); renderDetail(); };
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
  CSS.clear();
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

  // ideas archived to keep the files small (autotrader/archive.py) still count as tested
  // every unique idea tested anywhere (live records + archive + MacBook) once network_all.json is known
  const T = S.filter(tested), nT = d.network?.all_total || (T.length + (d.archive?.count || 0));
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
    ["Pass rate", nT ? pct(nP / nT, nP / nT < 0.01 ? 2 : 1) : "–", "all three tests"],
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
  chatInit(); renderMine(); renderNear(); renderCmpTray();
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
  // every other tested idea (archive + MacBook + pipeline records without a strategy file), from network_all.json
  // Until the full list is asked for, the other ~150k ideas come as a small density grid built with the site
  // (dashboard.json -> scatter_bins), so opening the page doesn't download and draw every dot.
  const have = new Set(pts.map((s) => s.name)), ex = [], SB = !ALL.cols && DATA.scatter_bins && DATA.scatter_bins.n ? DATA.scatter_bins : null;
  if (ALL.cols) { const c = ALL.cols; for (let i = 0; i < ALL.n; i++) if (c.sharpe[i] != null && c.dd[i] != null && !have.has(c.name[i])) ex.push(i); }
  const exPass = SB ? SB.passed.length : ex.filter((i) => ALL.cols.st[i]).length, exN = SB ? SB.n : ex.length;
  $("#sc-legend").innerHTML = `<span><i class="dot" style="background:${cDot}"></i>Failed (${(pts.filter((s) => !passedAll(s)).length + exN - exPass).toLocaleString()})</span>` +
    (exPass ? `<span><i class="dot" style="background:transparent;border:2px solid ${cPass}"></i>Passed elsewhere, waiting for the cloud re-test (${exPass.toLocaleString()})</span>` : "") +
    `<span><i class="dot" style="background:${cPass}"></i>Passed (${pts.filter((s) => passedAll(s) && !s.luck_flag).length})</span>` +
    `<span><i class="dot" style="background:${cLuck}"></i>Passed with luck warning (${pts.filter((s) => passedAll(s) && s.luck_flag).length})</span>` +
    `<span><i class="dot" style="background:${css("--zone")};border:1px solid ${css("--accent")}"></i>Pass zone</span>` +
    (SB ? `<span class="muted">Darker squares = more strategies in that spot. <button type="button" class="btn sm" id="sc-every">Show every dot</button></span>` : "");
  if (SB) $("#sc-every").onclick = (e) => { e.target.disabled = true; e.target.textContent = "Loading…"; allLoad().catch(() => { e.target.disabled = false; e.target.textContent = "Couldn't load, try again"; }); };
  if (!pts.length && !ex.length && !SB) { el.innerHTML = '<div class="empty">Shows up after the first batch is tested.</div>'; return; }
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
  el.innerHTML = (ex.length || SB ? `<canvas class="sc-all" width="${Math.round(W * (devicePixelRatio || 1))}" height="${Math.round(H * (devicePixelRatio || 1))}"></canvas>` : "") +
    `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Sharpe ratio against drawdown for ${(pts.length + ex.length).toLocaleString()} strategies">${g}</svg>`;
  const svg = el.querySelector("svg"), hl = svg.querySelector("#sc-hl");
  const xy = pts.map((s) => [X(s.backtest.max_drawdown), Y(s.backtest.sharpe), s]);
  // the extra dots go on a canvas under the chart (100k+ SVG circles would freeze the page); a grid finds the nearest
  const grid = new Map(), gk = (gx, gy) => (gx + 4096) * 8192 + gy + 4096;
  let cellAt = null;
  if (SB) {   // density squares + rings for the few that passed elsewhere
    const cv = el.querySelector("canvas"), g2 = cv.getContext("2d"), dpr = devicePixelRatio || 1;
    g2.setTransform(dpr, 0, 0, dpr, 0, 0); g2.beginPath(); g2.rect(m.l, m.t, W - m.l - m.r, H - m.t - m.b); g2.clip();
    const dx = SB.dd_max / SB.x, dy = (SB.sh_max - SB.sh_min) / SB.y, top = Math.log1p(Math.max(1, ...SB.cells.map((c) => c[2])));
    const box = (xi, yi) => { const x0 = X(xi * dx), x1 = X((xi + 1) * dx), y1 = Y(SB.sh_min + yi * dy), y0 = Y(SB.sh_min + (yi + 1) * dy); return [x0, y0, x1 - x0, y1 - y0]; };
    g2.fillStyle = cDot;
    for (const [xi, yi, n] of SB.cells) { const [x, y, w, h] = box(xi, yi); g2.globalAlpha = 0.1 + 0.75 * Math.log1p(n) / top; g2.fillRect(x, y, w + 0.4, h + 0.4); }
    g2.globalAlpha = 1; g2.strokeStyle = cPass; g2.lineWidth = 1.6;
    for (const [nm, sh, dd] of SB.passed) { const x = X(dd), y = Y(sh); g2.beginPath(); g2.arc(x, y, 3.5, 0, 7); g2.stroke();
      const k = gk((x / 8) | 0, (y / 8) | 0); (grid.get(k) || grid.set(k, []).get(k)).push([x, y, nm, sh, dd]); }
    const cells = new Map(SB.cells.map((c) => [c[0] * 10000 + c[1], c[2]]));
    cellAt = (px, py) => { const dd = (px - m.l) / (W - m.l - m.r) * xMax, sh = yMax - (py - m.t) / (H - m.t - m.b) * (yMax - yMin);
      if (dd < 0 || dd > xMax || sh < yMin || sh > yMax) return null;
      const xi = Math.min(SB.x - 1, Math.floor(dd / dx)), yi = Math.min(SB.y - 1, Math.floor((sh - SB.sh_min) / dy)), n = cells.get(xi * 10000 + yi);
      return n ? { n, dd0: xi * dx, dd1: (xi + 1) * dx, sh0: SB.sh_min + yi * dy, sh1: SB.sh_min + (yi + 1) * dy } : null; };
  }
  if (ex.length) {
    const cv = el.querySelector("canvas"), g2 = cv.getContext("2d"), dpr = devicePixelRatio || 1, c = ALL.cols;
    g2.setTransform(dpr, 0, 0, dpr, 0, 0);
    // drawn under the box and axes: put the canvas behind the svg, clip to the plot area
    g2.beginPath(); g2.rect(m.l, m.t, W - m.l - m.r, H - m.t - m.b); g2.clip();
    g2.fillStyle = cDot; g2.globalAlpha = 0.28; g2.beginPath();
    const ok = [];
    for (const i of ex) { const x = X(c.dd[i] / 1000), y = Y(c.sharpe[i] / 100); if (c.st[i]) { ok.push([x, y]); }
      else g2.rect(x - 1.3, y - 1.3, 2.6, 2.6);
      const k = gk((x / 8) | 0, (y / 8) | 0); (grid.get(k) || grid.set(k, []).get(k)).push([x, y, i]); }
    g2.fill(); g2.globalAlpha = 1; g2.strokeStyle = cPass; g2.lineWidth = 1.6;
    for (const [x, y] of ok) { g2.beginPath(); g2.arc(x, y, 3.5, 0, 7); g2.stroke(); }
  }
  const near = (e) => { const r = svg.getBoundingClientRect(), px = (e.clientX - r.left) * (W / r.width), py = (e.clientY - r.top) * (H / r.height);
    let best = null, bd = 400; for (const p of xy) { const dd = (p[0] - px) ** 2 + (p[1] - py) ** 2; if (dd < bd) { bd = dd; best = p; } }
    if (!best || bd > 16) { const gx = (px / 8) | 0, gy = (py / 8) | 0; let b2 = null, d2 = 64;
      for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (const q of grid.get(gk(gx + a, gy + b)) || []) {
        const dd = (q[0] - px) ** 2 + (q[1] - py) ** 2; if (dd < d2) { d2 = dd; b2 = q; } }
      if (b2 && (!best || d2 < bd)) { const s = SB ? { name: b2[2], extra: true, status: "passed", tests: { backtest: true, monte_carlo: true, black_day: true },
        meta: { family: "" }, backtest: { sharpe: b2[3], max_drawdown: b2[4] } } : allStub(ALL.cols.name[b2[2]]); best = [b2[0], b2[1], s]; } }
    return best; };
  const svgPt = (e) => { const r = svg.getBoundingClientRect(); return [(e.clientX - r.left) * (W / r.width), (e.clientY - r.top) * (H / r.height)]; };
  svg.onmousemove = (e) => { const p = near(e); if (!p) { hl.setAttribute("visibility", "hidden");
      const c = cellAt && cellAt(...svgPt(e));
      if (c) showTip(`<b>${c.n.toLocaleString()} tested ${c.n === 1 ? "strategy" : "strategies"} here</b><div class="muted">Sharpe ${num(c.sh0)} to ${num(c.sh1)} · drawdown ${pct(c.dd0)} to ${pct(c.dd1)}</div><div class="muted">Click to load every dot</div>`, e.clientX, e.clientY);
      else hideTip(); return; }
    hl.setAttribute("cx", p[0]); hl.setAttribute("cy", p[1]); hl.setAttribute("visibility", "visible");
    const s = p[2]; showTip(`<b>${esc(s.name)}</b><div class="muted">${s.extra ? (passedAll(s) ? "Passed (re-test pending)" : "Rejected") + " · " + esc((s.meta.family || "").replace(/_/g, " ")) : passedAll(s) ? "Passed all three tests" : esc((s.reasons || [])[0] || "Rejected")}</div>
      Sharpe <b>${num(s.backtest.sharpe)}</b> · drawdown <b>${pct(s.backtest.max_drawdown)}</b>${s.extra ? "" : ` · CAGR <b>${pct(s.backtest.cagr)}</b>`}<div class="muted">Click to open</div>`, e.clientX, e.clientY); };
  svg.onmouseleave = () => { hl.setAttribute("visibility", "hidden"); hideTip(); };
  svg.onclick = (e) => { const p = near(e); if (p) { hideTip(); openStrategy(p[2].name); return; }
    if (cellAt && cellAt(...svgPt(e))) { hideTip(); const b = $("#sc-every"); if (b) b.click(); } };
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
  .then((d) => { DATA = inflate(d); const h = decodeURIComponent((location.hash.match(/strategy=([^&]+)/) || [])[1] || ""); if (h) SEL = h; render(); showView();
    // Hosted / served copies pick up new data on their own every 5 minutes (snapshots stay fixed).
    if (!window.DASHBOARD_DATA) setInterval(() => { if (document.hidden) return;
      load(SRC).then((n) => { if (n.generated !== DATA.generated) { DATA = inflate(n); DETAIL.clear(); SHARDS.clear(); ALL_STUB.clear(); render(); if (ALL.cols) allLoad().catch(() => {}); } }).catch(() => {}); }, 5 * 60 * 1000); })
  .catch((e) => { $("#finding").textContent = "Couldn't load the results"; $("#finding-sub").textContent = `state/dashboard.json didn't load (${e.message}). Run python -m autotrader pipeline first.`; });

// ---- strategy network ---------------------------------------------------------
// Force-directed map: dots = strategies (colour = kind of rule, size = Sharpe), lines = bred-from,
// blended-with, moves-together, and pairings the system just queued (animated). Positions persist
// across re-renders so the map doesn't jump when new data arrives.
const KINDS = [["regime", "Regime switch", "--k1"], ["mr", "Mean reversion", "--k2"], ["xs", "Rotation / momentum", "--k3"],
  ["trend", "Trend following", "--k4"], ["blend", "Blend of rules", "--k5"], ["cal", "Calendar", "--k6"],
  ["pairs", "Pairs", "--k7"], ["pattern", "Chart patterns / price action", "--k8"], ["model", "Statistical / ML model", "--k9"],
  ["intraday", "Intraday session", "--k10"], ["other", "Hand-written / other", "--k0"]];
const EDGE_TYPES = [["lineage", "Bred from"], ["blend", "Blended with"], ["similar", "Moves together"], ["proposed", "Just queued"]];
const REG_LABEL = { bull_calm: "Bull, calm", bull_volatile: "Bull, volatile", bear_calm: "Bear, calm", bear_volatile: "Bear, volatile" };
const NET = { view: "strong", size: "overall", show: { lineage: true, blend: true, similar: true, proposed: true }, q: "",
  lw: (() => { try { return +(localStorage.getItem("at-net-lw") || 1.6) || 1.6; } catch (e) { return 1.6; } })(), pos: new Map(), home: new Map(), homeKey: "", pinned: new Set(), held: null, anim: null, k: 1, tx: 0, ty: 0, hover: null, raf: 0, alpha: 0, key: "", nodes: [], edges: [], adj: new Map(), t0: performance.now() };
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
  const allN = net.all_total || (ALL.cols ? ALL.n : 0);
  $("#net-view").innerHTML = [["strong", `Strongest (${nStrong})`], ["all", `With full results (${net.nodes.length.toLocaleString()})`],
    ["every", `Everything tested${allN ? ` (${allN.toLocaleString()})` : ""}`]]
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
  $("#network .net-tools").classList.toggle("every", NET.view === "every");
  if (NET.view === "every") { netAllShow(net, el); renderNetProposals(net); return; }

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
    `"Moves together" means monthly returns correlate at ${num(net.settings?.similar_corr ?? 0.8, 1)} or more. ${net.note || ""} Hold a dot and drag it to pull its connections along, drag empty space to move around, use + and − to zoom, click a dot to open it. "Reset layout" puts every dot back.`;
  netSetup(el);
  if (key !== NET.key) { NET.key = key; netLayout(); } else netDraw();
  renderNetProposals(net);
}

function netEdgeStyle() {
  return { lineage: { c: css("--ink"), a: 0.5, w: 1.1 }, blend: { c: css("--k5"), a: 0.8, w: 1.6 },
    similar: { c: css("--k1"), a: 0.35, w: 1, dash: [4, 3] }, proposed: { c: css("--good"), a: 0.95, w: 2, dash: [6, 4] } };
}

function netSetup(el) {
  const cv = $("#net-canvas");
  if (!cv || cv.dataset.ready) return;
  cv.dataset.ready = "1";
  let drag = null, moved = false;   // drag = {node, ...} while holding a dot, {pan, ...} while moving the map
  const pt = (e) => { const r = cv.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  const world = (x, y) => [(x - NET.tx) / NET.k, (y - NET.ty) / NET.k];
  cv.addEventListener("pointerdown", (e) => {
    const [x, y] = pt(e), n = NET.view === "every" ? null : netPick(x, y);
    NET.fit = false; NET.anim = null; moved = false; NET.sparkUntil = performance.now() + 8000; if (NET.view !== "every") netLoop(); cv.setPointerCapture(e.pointerId); hideTip();
    if (n) { const p = NET.pos.get(n.id), [wx, wy] = world(x, y); drag = { node: n, x, y, ox: p.x - wx, oy: p.y - wy }; NET.hover = n; NET.held = n; }
    else drag = { pan: true, x, y, tx: NET.tx, ty: NET.ty };
  });
  cv.addEventListener("pointermove", (e) => {
    const [x, y] = pt(e);
    if (drag) { const dx = x - drag.x, dy = y - drag.y; if (Math.abs(dx) + Math.abs(dy) > 3) { moved = true; cv.classList.add("dragging"); }
      if (drag.pan) { NET.tx = drag.tx + dx; NET.ty = drag.ty + dy; netDrawSoon(); return; }
      if (!moved) return;
      // hold-and-move: the dot follows the pointer and stays pinned; its links pull the connected dots along
      const p = NET.pos.get(drag.node.id), [wx, wy] = world(x, y);
      p.x = p.fx = wx + drag.ox; p.y = p.fy = wy + drag.oy; p.vx = p.vy = 0;
      NET.pinned.add(drag.node.id); NET.alpha = Math.max(NET.alpha, 0.3); netResetBtn(); netLoop(); return; }
    if (NET.view === "every") { const i = netAllPick(x, y); if (i !== ALL.hover) { ALL.hover = i; netDrawSoon(); }
      cv.classList.toggle("over-dot", i >= 0); if (i >= 0) showTip(netAllTip(i), e.clientX, e.clientY); else hideTip(); return; }
    const n = netPick(x, y);
    if (n !== NET.hover) { NET.hover = n; netDrawSoon(); }
    cv.classList.toggle("over-dot", !!n);
    if (n) {
      const s = netSharpe(n), links = NET.adj.get(n.id)?.size || 0;
      const reg = Object.entries(n.regime || {}).map(([k, v]) => `${REG_LABEL[k] || k} ${num(v)}`).join(" · ");
      showTip(`<b>${esc(n.id)}</b><div class="muted">${esc(KINDS.find((k) => k[0] === kindOf(n))[1])}${n.family ? " · " + esc(n.family.replace(/_/g, " ")) : ""}${n.gen ? ` · generation ${n.gen}` : ""}</div>
        Sharpe <b>${num(n.sharpe)}</b>${NET.size !== "overall" ? ` · shown <b>${num(s)}</b>` : ""} · drawdown <b>${pct(n.dd)}</b> · ${links} link${links === 1 ? "" : "s"}
        <div class="muted">${n.passed ? "Passed every test" : n.stage === "queued" ? "Queued for testing" : esc(n.stage || "")}${reg ? "<br>" + reg : ""}</div>
        <div class="muted">Hold and drag to move it · click to open</div>`, e.clientX, e.clientY);
    } else hideTip();
  });
  const end = (e) => {
    if (drag && !moved && NET.view === "every") { const [x, y] = pt(e), i = netAllPick(x, y);
      if (i >= 0) { hideTip(); openStrategy(ALL.cols.name[i]); } }
    if (drag && !moved && drag.node) { const n = drag.node; if (findStrategy(n.id)) { hideTip(); openStrategy(n.id); } }
    drag = null; NET.held = null; cv.classList.remove("dragging"); netDraw(); };
  cv.addEventListener("pointerup", end);
  cv.addEventListener("pointercancel", end);
  cv.addEventListener("pointerleave", () => { if (!drag) { NET.hover = null; ALL.hover = -1; hideTip(); netDraw(); } });
  $("#net-reset").onclick = netResetLayout;
  const lw = $("#net-lw"); lw.value = NET.lw;
  lw.oninput = () => { NET.lw = +lw.value; try { localStorage.setItem("at-net-lw", NET.lw); } catch (e) {} netDraw(); };
  el.querySelectorAll(".net-zoom button").forEach((b) => (b.onclick = () => {
    const z = +b.dataset.z, W = cv.clientWidth, H = cv.clientHeight;
    if (!z) { NET.fit = true; netFit(); } else { NET.fit = false; const cx = W / 2, cy = H / 2; NET.tx = cx - (cx - NET.tx) * z; NET.ty = cy - (cy - NET.ty) * z; NET.k *= z; }
    netDraw(); }));
  // only animate while the map is on screen
  NET.visible = true;
  if ("IntersectionObserver" in window) new IntersectionObserver((es) => { NET.visible = es[0].isIntersecting; if (NET.visible) netLoop(); }).observe(el);
}

function netHash(str) { let h = 2166136261; for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }

// "Reset layout": glide every dot back to where the map first settled, unpin them and fit the view
function netResetLayout() {
  if (NET.view === "every") { NET.fit = true; netFit(); netDraw(); return; }
  NET.pinned.clear(); NET.pos.forEach((p) => { delete p.fx; delete p.fy; });
  if (NET.homeKey === NET.key && NET.home.size) {
    const from = new Map(); NET.nodes.forEach((n) => { const p = NET.pos.get(n.id); if (p) from.set(n.id, [p.x, p.y]); });
    NET.anim = { from, t0: performance.now(), ms: REDUCED ? 0 : 650 }; NET.alpha = 0;
  } else { NET.pos.clear(); netLayout(); }
  NET.fit = true; netResetBtn(); netLoop();
}
function netResetBtn() { const b = $("#net-reset"); if (b) b.classList.toggle("lit", NET.pinned.size > 0); }

function netRadius(n) { const s = netSharpe(n); return s == null ? 2.5 : 2.5 + Math.max(0, Math.min(1.6, s)) * 5; }

// world coordinates: cluster per kind on a ring, so each kind of rule forms its own island
function netLayout() {
  // each kind of rule gets its own island; islands sit on a ring spaced by their size so they don't overlap
  const present = KINDS.map((k) => k[0]).map((k) => [k, NET.nodes.filter((n) => kindOf(n) === k).length]).filter((x) => x[1]);
  const rad = present.map(([, c]) => 14 * Math.sqrt(c) + 20), circ = rad.reduce((a, r) => a + 2 * r, 0), R = present.length > 1 ? circ / (2 * Math.PI) : 0;
  NET.centers = {}; let acc = 0;
  present.forEach(([k], i) => { acc += rad[i]; const a = (acc / circ) * Math.PI * 2 - Math.PI / 2; acc += rad[i];
    NET.centers[k] = [Math.cos(a) * R * 1.15, Math.sin(a) * R * 0.95]; });
  NET.nodes.forEach((n) => { if (!NET.pos.has(n.id)) { const c = NET.centers[kindOf(n)], h = netHash(n.id);
    // seeded by the name, so the starting map (and "Reset layout") looks the same on every visit
    NET.pos.set(n.id, { x: c[0] + ((h % 1000) / 1000 - 0.5) * 60, y: c[1] + ((((h / 1000) | 0) % 1000) / 1000 - 0.5) * 60, vx: 0, vy: 0 }); } });
  NET.alpha = 1; NET.fit = true; NET.sparkUntil = performance.now() + 8000;
  netLoop();
}

// fit the whole map in the box (until the person pans or zooms)
function netFit() {
  const cv = $("#net-canvas"), W = cv.clientWidth, H = cv.clientHeight; if (W < 50 || H < 50) return; let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  if (NET.view === "every") { if (!ALL.b) return; [x0, y0, x1, y1] = ALL.b; }
  else for (const n of NET.nodes) { const p = NET.pos.get(n.id); if (!p) continue; x0 = Math.min(x0, p.x); y0 = Math.min(y0, p.y); x1 = Math.max(x1, p.x); y1 = Math.max(y1, p.y); }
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
  for (const n of nodes) { const p = P.get(n.id); p.vx *= 0.6; p.vy *= 0.6;
    if (p.fx !== undefined) { p.x = p.fx; p.y = p.fy; p.vx = p.vy = 0; continue; }   // held or dropped dots stay put
    p.x += Math.max(-8, Math.min(8, p.vx)); p.y += Math.max(-8, Math.min(8, p.vy)); }
  NET.alpha *= NET.held ? 0.995 : 0.985;
}

const REDUCED = matchMedia("(prefers-reduced-motion: reduce)").matches;
function netLoop() {
  if (NET.raf) return;
  if (REDUCED && NET.alpha > 0.02 && !NET.held) { while (NET.alpha > 0.02) netTick(); if (NET.fit) netFit(); }
  const step = () => {
    NET.raf = 0;
    if (!NET.visible || !$("#net-canvas")) return;
    if (NET.anim) {   // gliding back to the original layout
      const a = NET.anim, f = a.ms ? Math.min(1, (performance.now() - a.t0) / a.ms) : 1, e = 1 - Math.pow(1 - f, 3);
      a.from.forEach(([x0, y0], id) => { const p = NET.pos.get(id), h = NET.home.get(id); if (!p || !h) return;
        p.x = x0 + (h[0] - x0) * e; p.y = y0 + (h[1] - y0) * e; p.vx = p.vy = 0; });
      if (f >= 1) NET.anim = null;
    } else if (NET.alpha > 0.02) { netTick(); netTick(); }
    if (NET.alpha <= 0.02 && !NET.anim && NET.homeKey !== NET.key && !NET.pinned.size) {   // first settle = the original layout
      NET.home = new Map(NET.nodes.map((n) => { const p = NET.pos.get(n.id); return [n.id, [p.x, p.y]]; })); NET.homeKey = NET.key; }
    if (NET.fit) netFit();
    netDraw();
    const sparks = !REDUCED && NET.show.proposed && performance.now() < (NET.sparkUntil || 0) && !document.hidden && NET.edges.some((e) => e.type === "proposed");
    if (NET.alpha > 0.02 || sparks || NET.anim) NET.raf = requestAnimationFrame(step);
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

// at most one repaint per frame, however fast the mouse moves
let NET_DRAW_RAF = 0;
function netDrawSoon() { if (!NET_DRAW_RAF) NET_DRAW_RAF = requestAnimationFrame(() => { NET_DRAW_RAF = 0; netDraw(); }); }
function netDraw() {
  if (NET.view === "every") return netAllDraw();
  const cv = $("#net-canvas"); if (!cv || !NET.nodes.length) return;
  const W = cv.clientWidth, H = cv.clientHeight, dpr = window.devicePixelRatio || 1;
  if (W < 50 || H < 50 || !(NET.k > 0)) return;   // hidden (other tab) or not laid out yet
  if (cv.width !== Math.round(W * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  const g = cv.getContext("2d"), P = NET.pos, st = netEdgeStyle(), hv = NET.hover, nb = hv ? NET.adj.get(hv.id) || new Set() : null;
  const q = NET.q, match = (n) => q && n.id.toLowerCase().includes(q);
  g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
  g.setTransform(dpr * NET.k, 0, 0, dpr * NET.k, dpr * NET.tx, dpr * NET.ty);
  const t = (performance.now() - NET.t0) / 1000;
  for (const type of ["similar", "lineage", "blend", "proposed"]) {
    if (!NET.show[type]) continue;
    const s = st[type], L = NET.lw; g.strokeStyle = s.c; g.setLineDash(s.dash ? s.dash.map((v) => v / NET.k) : []);
    if (type === "proposed") g.lineDashOffset = -t * 12 / NET.k;
    for (const pass of hv ? [false, true] : [true]) {   // with a hovered dot: faint lines first, its own links on top, bolder
      const own = hv && pass;   // "Line strength" scales width and opacity; a held / hovered dot's own links are drawn bold
      g.lineWidth = s.w * L * (own ? 2.2 : 1) / NET.k;
      g.globalAlpha = own ? 1 : pass ? Math.min(1, s.a * (0.45 + 0.55 * L)) : Math.min(0.25, s.a * 0.12 * L); g.beginPath();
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
    if (NET.pinned.has(n.id)) { g.beginPath(); g.arc(p.x, p.y, 1.6 / NET.k, 0, 7); g.fillStyle = bg; g.fill(); }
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

// ---- "Everything tested": every idea ever tested (live + archive + MacBook), loaded on demand -------------
// 100k+ dots, so no physics: each kind of rule is an island, dots placed on a sunflower spiral with the best
// Sharpe in the middle. Brighter = higher Sharpe; a ring = passed every test. Hover for numbers, click opens
// ones that still have full results.
const ALL = { cols: null, n: 0, gen: null, loading: null, hover: -1, x: null, y: null, b: null, grid: null, kind: null, err: "" };
const ALL_SP = 3, ALL_CELL = 6;   // spacing between dots / picking grid cell, in map units
const SRC_LABEL = { live: "full results kept", archive: "archived (summary kept)", laptop: "tested on the MacBook" };

function netAllShow(net, el) {
  netSetup(el); NET.nodes = []; NET.edges = []; NET.adj = new Map(); NET.hover = null;
  const gen = DATA.generated;
  if (ALL.cols && ALL.gen === gen) return netAllReady(net);
  $("#net-legend").innerHTML = ""; $("#net-note").textContent = "Loading every tested strategy…";
  allLoad().then(() => { if (NET.view === "every") netAllReady(DATA.network || {}); })
    .catch((e) => { if (NET.view === "every") $("#net-note").textContent = `Couldn't load the full list (${e.message}). It's built when the dashboard is published.`; });
}

// network_all.json: every idea ever tested. Loaded once per data refresh, shared by the map, the scatter,
// the "Tested" count and opening any dot.
function allLoad() {
  if (window.DASHBOARD_DATA) return Promise.reject(new Error("snapshot"));
  const gen = DATA.generated;
  if (ALL.loading && ALL.gen === gen) return ALL.loading;
  ALL.gen = gen;
  ALL.loading = load(SRC.replace(/dashboard\.json$/, "network_all.json")).then((d) => {
    if (!d.parts) return d;   // big tables come in parts (Cloudflare 25 MiB per-file limit): join the columns back
    return Promise.all(d.parts.map((p) => load(SRC.replace(/dashboard\.json$/, p)))).then((ps) => {
      d.cols = {}; for (const p of ps) for (const [c, v] of Object.entries(p.cols)) d.cols[c] = d.cols[c] ? d.cols[c].concat(v) : v;
      delete d.parts; return d; }); }).then((d) => {
    netAllPrep(d); ALL.at = new Map(d.cols.name.map((n, i) => [n, i]));
    const fresh = DATA.network && DATA.network.all_total !== ALL.n;
    if (DATA.network) DATA.network.all_total = ALL.n;
    renderScatter(DATA.strategies.filter(tested));
    if (fresh) render();
    if (SEL && !DATA.strategies.some((x) => x.name === SEL)) renderDetail();
    return d; })
    .catch((e) => { ALL.loading = null; ALL.gen = null; throw e; });
  return ALL.loading;
}

// a summary object for a dot that only network_all.json knows; its full entry comes from details/<shard>.json
const ALL_STUB = new Map();
function allStub(name) {
  if (ALL_STUB.has(name)) return ALL_STUB.get(name);
  const i = ALL.at ? ALL.at.get(name) : undefined; if (i === undefined) return null;
  const c = ALL.cols, L = ALL.lookup, st = c.st[i], fam = L.family[c.family[i]], sh = c.d && c.d[i] >= 0 ? L.shard[c.d[i]] : null;
  const s = { name, stage: st === 2 ? "forward_test" : "rejected", status: st ? "passed" : "rejected",
    meta: { description: fam ? fam.replace(/_/g, " ") : "", family: fam, timeframe: L.tf[c.tf[i]] },
    tests: st ? { backtest: true, monte_carlo: true, black_day: true } : {}, reasons: [],
    backtest: { sharpe: c.sharpe[i] == null ? null : c.sharpe[i] / 100, max_drawdown: c.dd[i] == null ? null : c.dd[i] / 1000 },
    monte_carlo: {}, black_day: {}, market: null, details: !!sh, shard: sh, extra: true,
    equity: {}, trades_recent: [], live_history: [], regime_perf: {}, history: [], yearly: {}, forward: null, live: null, rundown: null };
  ALL_STUB.set(name, s); return s;
}
const findStrategy = (name) => DATA.strategies.find((x) => x.name === name) || allStub(name);

const allKey = (gx, gy) => (gx + 1048576) * 2097152 + gy + 1048576;
const allBand = (s) => (s == null || s < 50 ? 0 : s < 100 ? 1 : 2);
// counting sort: ids 0..n-1 grouped by key(i) in 0..m-1 -> { ids, off } (group j = ids[off[j]] .. ids[off[j+1]-1])
function bucket(n, m, key) {
  const k = new Int32Array(n), off = new Int32Array(m + 1);
  for (let i = 0; i < n; i++) { k[i] = key(i); off[k[i] + 1]++; }
  for (let j = 0; j < m; j++) off[j + 1] += off[j];
  const ids = new Int32Array(n), at = off.slice(0, m);
  for (let i = 0; i < n; i++) ids[at[k[i]]++] = i;
  return { ids, off };
}
function netAllPrep(d) {
  const c = d.cols, n = c.name.length, L = d.lookup;
  const kind = new Array(n), x = new Float32Array(n), y = new Float32Array(n);
  const kinds = L.kind.map((k) => (KINDS.some((q) => q[0] === k) ? k : "other"));
  const count = {}; for (let i = 0; i < n; i++) { kind[i] = kinds[c.kind[i]]; count[kind[i]] = (count[kind[i]] || 0) + 1; }
  // 1) inside each island: groups (same rule on the same markets) packed on a sunflower spiral, best group
  //    in the middle; inside a group, members spiral out from its best idea
  const G = c.g || c.name.map((_, i) => i), groups = {}, gmem = new Map(), rank = new Int32Array(n);
  for (let i = 0; i < n; i++) { let m = gmem.get(G[i]); if (!m) { m = []; gmem.set(G[i], m); (groups[kind[i]] = groups[kind[i]] || []).push(m); } rank[i] = m.length; m.push(i); }
  const lx = new Float32Array(n), ly = new Float32Array(n), ext = {};
  for (const k of Object.keys(groups)) { let A = 0, e = 0;
    groups[k].forEach((m, gi) => {
      const gr = ALL_SP * Math.sqrt(m.length) + ALL_SP, a = Math.PI * (gr + ALL_SP * 1.6) ** 2;
      const rr = gi ? Math.sqrt((A + a / 2) / Math.PI) * 1.04 : 0, t = gi * 2.399963; A += a;
      const hx = rr * Math.cos(t), hy = rr * Math.sin(t); e = Math.max(e, rr + gr);
      m.forEach((i, j) => { const r = ALL_SP * Math.sqrt(j), u = j * 2.399963 + gi; lx[i] = hx + r * Math.cos(u); ly[i] = hy + r * Math.sin(u); }); });
    ext[k] = e; }
  // 2) islands on a ring, spaced by their size (same order and colours as the other views)
  const present = KINDS.map((k) => k[0]).filter((k) => count[k]);
  const rad = present.map((k) => ext[k] + 70), circ = rad.reduce((a, r) => a + 2 * r, 0), R = present.length > 1 ? circ / (2 * Math.PI) : 0;
  const ctr = {}, irad = {}; let acc = 0;
  present.forEach((k, i) => { acc += rad[i]; const a = (acc / circ) * Math.PI * 2 - Math.PI / 2; acc += rad[i]; ctr[k] = [Math.cos(a) * R * 1.08, Math.sin(a) * R * 1.08]; irad[k] = ext[k]; });
  const grid = new Map(); let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
  for (let i = 0; i < n; i++) {
    x[i] = ctr[kind[i]][0] + lx[i]; y[i] = ctr[kind[i]][1] + ly[i];
    x0 = Math.min(x0, x[i]); y0 = Math.min(y0, y[i]); x1 = Math.max(x1, x[i]); y1 = Math.max(y1, y[i]);
    const g = allKey(Math.floor(x[i] / ALL_CELL), Math.floor(y[i] / ALL_CELL)); (grid.get(g) || grid.set(g, []).get(g)).push(i);
  }
  // 3) links: each variation hangs off a better one in its group (a tree, 3 per branch), plus bred-from and blended-with
  const es = [], et = [], ety = [];
  for (const m of gmem.values()) for (let j = 1; j < m.length; j++) { es.push(m[(j - 1) / 3 | 0]); et.push(m[j]); ety.push(0); }
  if (c.p) for (let i = 0; i < n; i++) { if (c.p[i] >= 0 && G[c.p[i]] !== G[i]) { es.push(c.p[i]); et.push(i); ety.push(1); }
    if (c.b && c.b[i] >= 0) { es.push(c.b[i]); et.push(i); ety.push(2); } }
  const E = { s: Int32Array.from(es), t: Int32Array.from(et), ty: Uint8Array.from(ety) };
  // drawing order, prepared once: dots grouped by (kind, Sharpe band), links by (variation per kind | bred | blend),
  // so a redraw walks each group once instead of scanning all ~150k rows 30+ times
  const kix = new Map(KINDS.map((q, j) => [q[0], j])), nk = KINDS.length;
  E.bk = bucket(E.s.length, nk + 2, (e) => (E.ty[e] ? nk - 1 + E.ty[e] : kix.get(kind[E.t[e]])));
  const D = bucket(n, nk * 3, (i) => kix.get(kind[i]) * 3 + allBand(c.sharpe[i]));
  Object.assign(ALL, { E, D, base: null, baseKey: "", passIdx: null, irad, rank, cols: c, lookup: L, n, x, y, kind, count, ctr, grid, b: [x0, y0, x1, y1], by: d.by_source || {}, hover: -1 });
}

function netAllReady(net) {
  const by = ALL.by, total = ALL.n;
  const cnt = [0, 0, 0]; if (ALL.E) for (const t of ALL.E.ty) cnt[t]++;
  $("#net-edges").innerHTML = ALL_EDGES.map(([, l, v], i) => `<label><input type="checkbox" data-ae="${i}" ${ALL_SHOW[i] ? "checked" : ""}><i style="border-top-color:${css(v)};border-top-style:solid"></i>${l} (${cnt[i].toLocaleString()})</label>`).join("");
  $("#net-edges").querySelectorAll("input").forEach((x) => (x.onchange = () => { ALL_SHOW[+x.dataset.ae] = x.checked; netDraw(); }));
  $("#net-view").querySelector('[data-v="every"]').textContent = `Everything tested (${total.toLocaleString()})`;
  $("#net-legend").innerHTML = KINDS.filter(([k]) => ALL.count[k]).map(([k, l, v]) => `<span><i class="dot" style="background:${css(v)}"></i>${l} (${ALL.count[k].toLocaleString()})</span>`).join("") +
    `<span><i class="dot" style="background:transparent;border:2px solid ${css("--ink")}"></i>Passed every test</span>`;
  $("#net-note").textContent = `Every strategy tested so far: ${total.toLocaleString()} (${(by.live || 0).toLocaleString()} with full results, ` +
    `${(by.archive || 0).toLocaleString()} archived with their summary numbers, ${(by.laptop || 0).toLocaleString()} tested on the MacBook). ` +
    `Each island is one kind of rule. Inside it, every small web is one rule on one set of markets: its best version sits in the middle and each variation hangs off a better one. Dark lines show which strategy another was bred from, pink lines blends. Brighter dots have a higher Sharpe. ` +
    `Hover a dot for its numbers, click one with full results to open it, drag to move around, + and − to zoom.`;
  NET.key = "every:" + ALL.gen; NET.fit = true; netFit(); netDraw();
}

function netAllPick(sx, sy) {
  if (!ALL.cols) return -1;
  const wx = (sx - NET.tx) / NET.k, wy = (sy - NET.ty) / NET.k, gx = Math.floor(wx / ALL_CELL), gy = Math.floor(wy / ALL_CELL);
  const lim = Math.max(ALL_SP * 0.7, 6 / NET.k); let best = -1, bd = lim * lim;
  const reach = Math.ceil(lim / ALL_CELL);
  for (let i = -reach; i <= reach; i++) for (let j = -reach; j <= reach; j++) {
    const L = ALL.grid.get(allKey(gx + i, gy + j)); if (!L) continue;
    for (const k of L) { const d = (ALL.x[k] - wx) ** 2 + (ALL.y[k] - wy) ** 2; if (d < bd) { bd = d; best = k; } } }
  return best;
}

const ALL_EDGES = [["variant", "Variation of", "--k0"], ["lineage", "Bred from", "--ink"], ["blend", "Blended with", "--k5"]];
const ALL_SHOW = [true, true, true];
function netAllEdges(g, k, vx0, vy0, vx1, vy1, faint) {
  const E = ALL.E, X = ALL.x, Y = ALL.y, L = NET.lw; if (!E) return;
  const out = (a, b) => (X[a] < vx0 && X[b] < vx0) || (X[a] > vx1 && X[b] > vx1) || (Y[a] < vy0 && Y[b] < vy0) || (Y[a] > vy1 && Y[b] > vy1);
  // lines shorter than ~3 screen pixels are invisible anyway; past a budget, draw an even sample so a zoomed-out
  // view stays smooth (zoom in and every line is drawn)
  const min2 = (3 / k) ** 2, ok = new Uint8Array(E.s.length); let vis = 0;
  for (let e = 0; e < E.s.length; e++) { if (!ALL_SHOW[E.ty[e]]) continue; const a = E.s[e], b = E.t[e];
    if (out(a, b) || (X[a] - X[b]) ** 2 + (Y[a] - Y[b]) ** 2 < min2) continue; ok[e] = 1; vis++; }
  const step = Math.max(1, Math.ceil(vis / 8000)); let seen = 0;
  for (let e = 0; e < E.s.length; e++) if (ok[e] && E.ty[e] !== 2 && (seen++ % step)) ok[e] = 0;   // blends are few: keep all
  ALL.sampled = step > 1;
  const nk = KINDS.length, { ids, off } = E.bk;
  const path = (j) => { g.beginPath(); for (let q = off[j]; q < off[j + 1]; q++) { const e = ids[q]; if (!ok[e]) continue;
    const a = E.s[e], b = E.t[e]; g.moveTo(X[a], Y[a]); g.lineTo(X[b], Y[b]); } g.stroke(); };
  // variations: coloured like their island; thin, so the dots stay readable
  if (ALL_SHOW[0]) KINDS.forEach(([kk, , v], j) => { if (!ALL.count[kk] || off[j] === off[j + 1]) return;
    g.strokeStyle = css(v); g.globalAlpha = faint ? 0.04 : Math.min(0.9, 0.22 * L); g.lineWidth = Math.max(0.5 / k, ALL_SP * 0.12) * L; path(j); });
  for (const ty of [1, 2]) { if (!ALL_SHOW[ty]) continue;
    g.strokeStyle = css(ALL_EDGES[ty][2]); g.globalAlpha = faint ? 0.04 : Math.min(0.9, (ty === 1 ? 0.09 : 0.5) * L); g.lineWidth = (ty === 1 ? 0.8 : 1.4) * L / k;
    path(nk - 1 + ty); }
  g.globalAlpha = 1;
}
function netAllHoverLinks(g, k) {   // the hovered dot's own links, bold
  const E = ALL.E, X = ALL.x, Y = ALL.y, hv = ALL.hover; if (!E || hv < 0) return;
  g.globalAlpha = 1; g.strokeStyle = css("--ink"); g.lineWidth = 2 * NET.lw / k; g.beginPath(); ALL.hlinks = 0;
  for (let e = 0; e < E.s.length; e++) { if ((E.s[e] !== hv && E.t[e] !== hv) || !ALL_SHOW[E.ty[e]]) continue; ALL.hlinks++;
    g.moveTo(X[E.s[e]], Y[E.s[e]]); g.lineTo(X[E.t[e]], Y[E.t[e]]); }
  g.stroke();
}

function netAllLinkText(i) {
  const E = ALL.E, c = ALL.cols; if (!E) return ""; let v = 0, p = -1, b = -1;
  for (let e = 0; e < E.s.length; e++) { if (E.s[e] !== i && E.t[e] !== i) continue; if (E.ty[e] === 0) v++; else if (E.ty[e] === 1 && E.t[e] === i) p = E.s[e]; else if (E.ty[e] === 2 && E.t[e] === i) b = E.s[e]; }
  const m = c.g ? ALL.rank[i] : 0, parts = [];
  if (v) parts.push(`${v} variation link${v === 1 ? "" : "s"}${m === 0 ? " (best of its group)" : ""}`);
  if (p >= 0) parts.push(`bred from ${esc(c.name[p])}`);
  if (b >= 0) parts.push(`blended with ${esc(c.name[b])}`);
  return parts.length ? `<div class="muted">${parts.join(" · ")}</div>` : "";
}

function netAllTip(i) {
  const c = ALL.cols, L = ALL.lookup, s = c.sharpe[i], dd = c.dd[i], fam = L.family[c.family[i]], src = L.src[c.src[i]], tf = L.tf[c.tf[i]];
  const st = c.st[i] === 2 ? "On paper / approved" : c.st[i] === 1 ? "Passed every test" : "Rejected";
  const open = true;
  return `<b>${esc(c.name[i])}</b><div class="muted">${esc(KINDS.find((k) => k[0] === ALL.kind[i])[1])}${fam ? " · " + esc(fam.replace(/_/g, " ")) : ""}${tf && tf !== "1d" ? " · " + esc(tf) + " bars" : ""}</div>
    Sharpe <b>${s == null ? "–" : num(s / 100)}</b> · drawdown <b>${dd == null ? "–" : pct(dd / 1000)}</b>
    <div class="muted">${st} · ${esc(SRC_LABEL[src] || src)}</div>${netAllLinkText(i)}${open ? '<div class="muted">Click to open</div>' : ""}`;
}

function netAllDraw() {
  const cv = $("#net-canvas"); if (!cv || !ALL.cols) return;
  const W = cv.clientWidth, H = cv.clientHeight, dpr = window.devicePixelRatio || 1;
  if (W < 50 || H < 50 || !(NET.k > 0)) return;
  if (cv.width !== Math.round(W * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  const g = cv.getContext("2d"), k = NET.k, c = ALL.cols, X = ALL.x, Y = ALL.y;
  // everything but the hovered dot is drawn once per view (pan / zoom / search / settings) into a cached layer,
  // so moving the mouse over 150k dots only repaints the highlight
  const key = [W, H, dpr, k, NET.tx, NET.ty, NET.q, NET.lw, ALL_SHOW.join(), ALL.gen].join("|");
  if (ALL.baseKey !== key || !ALL.base) { netAllBase(W, H, dpr); ALL.baseKey = key; }
  g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, cv.width, cv.height); g.drawImage(ALL.base, 0, 0);
  if (ALL.hover < 0) return;
  g.setTransform(dpr * k, 0, 0, dpr * k, dpr * NET.tx, dpr * NET.ty);
  netAllHoverLinks(g, k);
  const sz = Math.max(ALL_SP * 0.62, 1.3 / k), i = ALL.hover;
  g.fillStyle = css("--ink"); g.font = `600 ${11.5 / k}px Inter, system-ui, sans-serif`; g.textAlign = "center";
  g.beginPath(); g.arc(X[i], Y[i], sz * 1.4, 0, 7); g.lineWidth = 2 / k; g.strokeStyle = css("--ink"); g.stroke();
  g.fillText(c.name[i], X[i], Y[i] - sz * 1.4 - 6 / k);
}
function netAllBase(W, H, dpr) {
  const cv = ALL.base || (ALL.base = document.createElement("canvas"));
  if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  const g = cv.getContext("2d"), k = NET.k, c = ALL.cols, q = NET.q, X = ALL.x, Y = ALL.y;
  g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
  g.setTransform(dpr * k, 0, 0, dpr * k, dpr * NET.tx, dpr * NET.ty);
  const vx0 = -NET.tx / k - 4, vy0 = -NET.ty / k - 4, vx1 = (W - NET.tx) / k + 4, vy1 = (H - NET.ty) / k + 4;
  const sz = Math.max(ALL_SP * 0.62, 1.3 / k), h = sz / 2;   // square dots, never smaller than ~1 screen pixel
  // three brightness bands by Sharpe; with a search, everything else is faded
  netAllEdges(g, k, vx0, vy0, vx1, vy1, !!q);
  const alpha = q ? [0.06, 0.08, 0.1] : [0.28, 0.6, 1];
  const match = q ? (i) => c.name[i].toLowerCase().includes(q) : null, hits = [], { ids, off } = ALL.D;
  KINDS.forEach(([kk, , v], j) => {
    if (!ALL.count[kk]) return;
    g.fillStyle = css(v);
    for (let b = 0; b < 3; b++) {
      const B = j * 3 + b; if (off[B] === off[B + 1]) continue;
      g.globalAlpha = alpha[b]; g.beginPath();
      for (let p = off[B]; p < off[B + 1]; p++) {
        const i = ids[p], x = X[i], y = Y[i]; if (x < vx0 || x > vx1 || y < vy0 || y > vy1) continue;
        if (match && match(i)) { if (hits.length < 30000) hits.push(i); continue; }
        g.rect(x - h, y - h, sz, sz);
      }
      g.fill();
    }
  });
  g.globalAlpha = 1;
  const col = Object.fromEntries(KINDS.map(([kk, , v]) => [kk, css(v)]));
  for (const i of hits) { g.fillStyle = col[ALL.kind[i]]; g.fillRect(X[i] - h * 1.6, Y[i] - h * 1.6, sz * 1.6, sz * 1.6); }
  if (k * ALL_SP > 2.2) {   // rings for passes once dots are big enough to see them
    g.strokeStyle = css("--ink"); g.lineWidth = 1.2 / k; g.beginPath();
    for (const i of ALL.passIdx || (ALL.passIdx = Array.from({ length: ALL.n }, (_, j) => j).filter((j) => c.st[j]))) {
      const x = X[i], y = Y[i]; if (x < vx0 || x > vx1 || y < vy0 || y > vy1) continue;
      g.moveTo(x + sz, y); g.arc(x, y, sz, 0, 7); }
    g.stroke();
  }
  // island labels with counts, then searched names
  g.font = `600 ${12 / k}px Inter, system-ui, sans-serif`; g.textAlign = "center"; g.fillStyle = css("--muted");
  for (const [kk, l] of KINDS) { if (!ALL.count[kk]) continue; const [cx, cy] = ALL.ctr[kk], r = ALL.irad[kk];
    g.fillText(`${l} (${ALL.count[kk].toLocaleString()})`, cx, cy - r - 8 / k); }
  g.fillStyle = css("--ink"); g.font = `600 ${11.5 / k}px Inter, system-ui, sans-serif`;
  for (const i of hits.slice(0, 12)) {
    g.beginPath(); g.arc(X[i], Y[i], sz * 1.4, 0, 7); g.lineWidth = 2 / k; g.strokeStyle = css("--ink"); g.stroke();
    g.fillText(c.name[i], X[i], Y[i] - sz * 1.4 - 6 / k); }
  if (q) $("#net-note").dataset.hits = hits.length;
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

// ---- views: dashboard / build a strategy / ask the AI ------------------------------------------
function showView() {
  const h = location.hash, build = h === "#build";
  $("#view-dash").hidden = build; $("#view-build").hidden = !build;
  document.querySelectorAll(".tabs a").forEach((a) => a.setAttribute("aria-current",
    (a.dataset.view === "build") === build && (a.dataset.view !== "ask" || h === "#ask") && !(a.dataset.view === "dash" && h === "#ask") ? "page" : "false"));
  if (build) { builderInit(); window.scrollTo(0, 0); }
  if (h === "#ask") { $("#ask").scrollIntoView({ behavior: REDUCED ? "auto" : "smooth" }); setTimeout(() => $("#chat-in").focus({ preventScroll: true }), 400); }
  if (!build && (NET.nodes.length || NET.view === "every")) setTimeout(netDraw, 0);
}
addEventListener("hashchange", () => { if (!location.hash.startsWith("#strategy=")) showView(); });
document.querySelectorAll(".tabs a").forEach((a) => a.addEventListener("click", (e) => {
  if (a.dataset.view === "dash") { e.preventDefault(); history.pushState(null, "", location.pathname + location.search); showView(); window.scrollTo({ top: 0 }); }
  else if (a.dataset.view === "ask" && location.hash === "#ask") { e.preventDefault(); showView(); }
}));
$("#chat-fab").onclick = () => { if (location.hash !== "#ask") location.hash = "#ask"; else showView(); };
if ("IntersectionObserver" in window) new IntersectionObserver((es) => $("#chat-fab").classList.toggle("away", es[0].isIntersecting)).observe($("#ask"));

// ---- rule language (same grammar as autotrader/custom.py; the Action re-checks with the Python one) --
const RULE = {
  series: ["open", "high", "low", "close", "volume", "hl2", "hlc3", "ohlc4", "hour", "minute", "time_of_day", "dayofweek",
    "dayofmonth", "month", "session_open", "prev_close", "vwap", "bar_index"],
  intradayOnly: ["hour", "minute", "time_of_day", "session_open", "prev_close", "vwap"],
  funcs: { sma: [2, 2, "simple moving average: sma(close, 50)"], ema: [2, 2, "exponential average: ema(close, 20)"],
    rma: [2, 2, "Wilder average"], wma: [2, 2, "weighted average"], rsi: [2, 2, "RSI 0-100: rsi(close, 14)"],
    atr: [1, 1, "average true range: atr(14)"], highest: [1, 2, "highest of the last n bars: highest(high, 20)"],
    lowest: [1, 2, "lowest of the last n bars: lowest(low, 20)"], stdev: [2, 2, "standard deviation"],
    zscore: [2, 2, "standard deviations from the n-bar mean"], roc: [2, 2, "% change over n bars"],
    change: [1, 2, "x minus x n bars ago"], mom: [2, 2, "momentum: x minus x n bars ago"],
    crossover: [2, 2, "a crosses above b"], crossunder: [2, 2, "a crosses below b"], cross: [2, 2, "a crosses b either way"],
    rising: [2, 2, "went up n bars in a row"], falling: [2, 2, "went down n bars in a row"],
    bb_upper: [3, 3, "upper Bollinger band: bb_upper(close, 20, 2)"], bb_lower: [3, 3, "lower Bollinger band"], bb_basis: [2, 2, "Bollinger middle line"],
    macd: [3, 3, "MACD line: macd(close, 12, 26)"], macd_signal: [4, 4, "MACD signal: macd_signal(close, 12, 26, 9)"],
    macd_hist: [4, 4, "MACD histogram"], stoch: [1, 1, "stochastic %K: stoch(14)"], abs: [1, 1, "absolute value"],
    max: [2, 2, "larger of two"], min: [2, 2, "smaller of two"], nz: [1, 2, "replace missing values"], log: [1, 1, "natural log"], sqrt: [1, 1, "square root"] },
};
function ruleTokens(src) {
  const re = /\s*(?:(\d+\.?\d*(?:[eE][-+]?\d+)?|\.\d+)|([A-Za-z_][A-Za-z0-9_.]*)|(==|!=|<=|>=|&&|\|\||[-+*/%<>()\[\],?:!]))/y;
  const words = { and: "and", or: "or", not: "not", "&&": "and", "||": "or", "!": "not" };
  src = src.trim(); if (!src) throw new Error("empty rule"); if (src.length > 600) throw new Error("rule is longer than 600 characters");
  const out = []; re.lastIndex = 0;
  while (re.lastIndex < src.length) {
    const at = re.lastIndex, m = re.exec(src);
    if (!m || re.lastIndex === at) { const rest = src.slice(at).trim(); if (!rest) break; throw new Error(`can't read '${rest.slice(0, 20)}'`); }
    if (m[1] !== undefined) out.push(["num", parseFloat(m[1])]);
    else if (m[2] !== undefined) { const low = m[2].toLowerCase(); out.push(words[low] ? ["op", words[low]] : ["name", low]); }
    else if (m[3] !== undefined) out.push(["op", words[m[3]] || m[3]]);
  }
  out.push(["end", null]); return out;
}
function ruleParse(src) {   // returns the set of names used; throws Error with a plain message
  const t = ruleTokens(src); let i = 0; const names = new Set();
  const peek = (k, v) => t[i][0] === k && (v === undefined || t[i][1] === v);
  const take = (k, v) => { if (k !== undefined && !peek(k, v)) throw new Error(`expected ${v || k} but found ${t[i][1] ?? "the end"}`); return t[i++]; };
  const canon = (n) => n.replace(/^(ta|math|strategy)\./, "");
  const ternary = () => { orx(); if (peek("op", "?")) { take(); ternary(); take("op", ":"); ternary(); } };
  const orx = () => { andx(); while (peek("op", "or")) { take(); andx(); } };
  const andx = () => { notx(); while (peek("op", "and")) { take(); notx(); } };
  const notx = () => { if (peek("op", "not")) { take(); notx(); } else cmp(); };
  const cmp = () => { add(); while (["<", ">", "<=", ">=", "==", "!="].some((o) => peek("op", o))) { take(); add(); } };
  const add = () => { mul(); while (peek("op", "+") || peek("op", "-")) { take(); mul(); } };
  const mul = () => { unary(); while (["*", "/", "%"].some((o) => peek("op", o))) { take(); unary(); } };
  const unary = () => { if (peek("op", "-") || peek("op", "+")) { take(); unary(); } else postfix(); };
  const postfix = () => { primary(); while (peek("op", "[")) { take(); const k = take("num")[1];
    if (k !== Math.floor(k) || k < 0 || k > 1000) throw new Error("history like close[1] needs a whole number from 0 up"); take("op", "]"); } };
  const primary = () => {
    if (peek("num")) { take(); return; }
    if (peek("op", "(")) { take(); ternary(); take("op", ")"); return; }
    if (peek("name")) {
      const name = canon(take()[1]);
      if (peek("op", "(")) { take(); let n = 0; if (!peek("op", ")")) { ternary(); n++; while (peek("op", ",")) { take(); ternary(); n++; } } take("op", ")");
        const f = RULE.funcs[name]; if (!f) throw new Error(`unknown function '${name}'`);
        if (n < f[0] || n > f[1]) throw new Error(`${name}() takes ${f[0] === f[1] ? f[0] : f[0] + " to " + f[1]} values, got ${n}`); return; }
      if (name === "true" || name === "false") return;
      if (!RULE.series.includes(name)) throw new Error(`unknown name '${name}'`);
      names.add(name); return;
    }
    throw new Error(`unexpected '${t[i][1] ?? "end of rule"}'`);
  };
  ternary(); if (!peek("end")) throw new Error(`unexpected '${t[i][1]}'`);
  return names;
}

// ---- Pine Script -> rules -----------------------------------------------------------------------
function pineToSpec(src) {
  const notes = [];
  const lines = src.replace(/\r/g, "").split("\n").map((l) => l.replace(/\/\/.*$/, "").replace(/\s+$/, ""));
  // join continuation lines (Pine wraps long expressions by indenting the next line)
  const L = [];
  for (const l of lines) { if (!l.trim()) { L.push(""); continue; }
    const prev = L.length ? L[L.length - 1] : "";
    if (prev && /(\b(and|or)|[,(+\-*/?:<>=])\s*$/.test(prev)) L[L.length - 1] = prev + " " + l.trim(); else L.push(l); }
  const vars = {}, title = (src.match(/strategy\(\s*(?:title\s*=\s*)?["']([^"']+)["']/) || [])[1] || "";
  const arg = (call, name, pos) => { const m = call.match(new RegExp("\\b" + name + "\\s*=\\s*([^,()]+(?:\\([^()]*\\))?)")); if (m) return m[1].trim();
    const parts = splitArgs(call); return pos != null && parts[pos] && !/=/.test(parts[pos].replace(/[=!<>]=/g, "")) ? parts[pos].trim() : null; };
  const longs = { entry: [], ids: new Set() }, shorts = { entry: [], ids: new Set() }, closes = [], exitsAll = [];
  let stop = null, tp = null;
  const handle = (stmt, cond) => {
    stmt = stmt.trim();
    let m = stmt.match(/^strategy\.entry\s*\((.*)\)\s*$/);
    if (m) { const inner = m[1], id = (inner.match(/^\s*["']([^"']*)["']/) || [])[1] || "";
      const dir = /strategy\.short|direction\s*=\s*strategy\.short/.test(inner) ? shorts : longs;
      const when = arg(inner, "when"); const c = [cond, when].filter(Boolean).join(") and (");
      dir.entry.push(c ? (c.includes(") and (") ? "(" + c + ")" : c) : "true"); dir.ids.add(id); return; }
    m = stmt.match(/^strategy\.close_all\s*\((.*)\)\s*$/);
    if (m) { const when = arg(m[1], "when"); exitsAll.push([cond, when].filter(Boolean).map((x) => "(" + x + ")").join(" and ") || "true"); return; }
    m = stmt.match(/^strategy\.close\s*\((.*)\)\s*$/);
    if (m) { const id = (m[1].match(/^\s*["']([^"']*)["']/) || [])[1] || ""; const when = arg(m[1], "when");
      closes.push([id, [cond, when].filter(Boolean).map((x) => "(" + x + ")").join(" and ") || "true"]); return; }
    m = stmt.match(/^strategy\.exit\s*\((.*)\)\s*$/);
    if (m) { const s = m[1];
      const sl = s.match(/stop\s*=\s*strategy\.position_avg_price\s*\*\s*\(\s*1\s*-\s*([\w.]+)\s*(?:\/\s*100)?\s*\)/), tpm = s.match(/limit\s*=\s*strategy\.position_avg_price\s*\*\s*\(\s*1\s*\+\s*([\w.]+)\s*(?:\/\s*100)?\s*\)/);
      const resolve = (x) => { const v = vars[x]; return v != null && !isNaN(+v) ? +v : +x; };
      if ((sl && isNaN(resolve(sl[1]))) || (tpm && isNaN(resolve(tpm[1])))) { notes.push("A stop or target in strategy.exit isn't a plain number; set the stop loss % below."); return; }
      if (sl) { let v = resolve(sl[1]); if (/\/\s*100/.test(sl[0]) || v > 1) v /= 100; stop = v; }
      if (tpm) { let v = resolve(tpm[1]); if (/\/\s*100/.test(tpm[0]) || v > 1) v /= 100; tp = v; }
      if (!sl && !tpm) notes.push("strategy.exit with ticks or prices isn't supported; add a stop loss % below instead");
      return; }
    if (/^strategy\.(order|cancel)/.test(stmt)) notes.push("strategy.order / cancel isn't supported and was skipped");
  };
  for (let i = 0; i < L.length; i++) {
    const raw = L[i]; if (!raw.trim()) continue;
    const line = raw.trim(), ind = raw.length - raw.trimStart().length;
    if (/^(strategy|indicator|study)\s*\(/.test(line) || /^(plot|plotshape|plotchar|bgcolor|alertcondition|alert|fill|hline|barcolor|label|line|table)\b/.test(line) || line.startsWith("@") || line.startsWith("//@")) continue;
    let m = line.match(/^\[\s*([\w\s,]+)\]\s*:?=\s*ta\.(bb|macd)\s*\((.*)\)\s*$/);
    if (m) { const names = m[1].split(",").map((x) => x.trim()), a = splitArgs(m[3]);
      if (m[2] === "bb") { [`bb_basis(${a[0]}, ${a[1]})`, `bb_upper(${a[0]}, ${a[1]}, ${a[2]})`, `bb_lower(${a[0]}, ${a[1]}, ${a[2]})`].forEach((v, k) => names[k] && names[k] !== "_" && (vars[names[k]] = v)); }
      else { [`macd(${a[0]}, ${a[1]}, ${a[2]})`, `macd_signal(${a[0]}, ${a[1]}, ${a[2]}, ${a[3]})`, `macd_hist(${a[0]}, ${a[1]}, ${a[2]}, ${a[3]})`].forEach((v, k) => names[k] && names[k] !== "_" && (vars[names[k]] = v)); }
      continue; }
    m = line.match(/^(?:var\s+|varip\s+)?(?:(?:int|float|bool|series\s+\w+|simple\s+\w+)\s+)?([A-Za-z_]\w*)\s*:?=\s*(.+)$/);
    if (m && !/^(if|for|while)\b/.test(line) && !/^strategy\./.test(line)) {
      let v = m[2].trim();
      const inp = v.match(/^input(?:\.\w+)?\s*\((.*)\)$/);
      if (inp) { const a = splitArgs(inp[1]); const dv = (inp[1].match(/defval\s*=\s*([^,]+)/) || [])[1] || a[0]; v = (dv || "").trim();
        if (/^["']/.test(v)) { vars[m[1]] = null; continue; } }
      vars[m[1]] = v; continue; }
    m = line.match(/^if\s+(.+)$/);
    if (m) { const cond = m[1].trim();
      // statements in the indented block below; a one-line "if cond strategy.x()" isn't Pine, so only blocks
      let j = i + 1;
      while (j < L.length && (!L[j].trim() || L[j].length - L[j].trimStart().length > ind)) { if (L[j].trim()) {
        const inner = L[j].trim();
        if (/^if\s/.test(inner)) { const c2 = inner.slice(3).trim(); let k = j + 1, ind2 = L[j].length - L[j].trimStart().length;
          while (k < L.length && (!L[k].trim() || L[k].length - L[k].trimStart().length > ind2)) { if (L[k].trim()) handle(L[k], `(${cond}) and (${c2})`); k++; } j = k; continue; }
        if (/^else/.test(inner)) break;
        handle(inner, cond); } j++; }
      // an else branch: run its statements with the condition negated
      if (j < L.length && /^else\s*$/.test(L[j].trim())) { let k = j + 1; while (k < L.length && (!L[k].trim() || L[k].length - L[k].trimStart().length > ind)) { if (L[k].trim()) handle(L[k], `not (${cond})`); k++; } j = k; }
      i = j - 1; continue; }
    if (/^strategy\./.test(line)) { handle(line, null); continue; }
  }
  // put variables into the rules (repeat for variables made of variables)
  const expand = (e) => { if (!e) return e; for (let n = 0; n < 12; n++) { const before = e;
    e = e.replace(/\b[A-Za-z_]\w*\b(?!\s*\()/g, (w, off, str) => { if (str[off - 1] === "." || !(w in vars) || vars[w] == null) return w;
      const v = vars[w]; return /^[\w.]+$/.test(v) ? v : "(" + v + ")"; }); if (e === before) break; } return e; };
  const orAll = (xs) => xs.length ? (xs.length === 1 ? xs[0] : xs.map((x) => "(" + x + ")").join(" or ")) : "";
  const spec = { name: title ? title.toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_|_$/g, "").slice(0, 40) : "",
    description: title ? `${title} (converted from Pine Script)` : "Converted from Pine Script", built_from: "pine" };
  spec.entry = expand(orAll(longs.entry)); spec.short_entry = expand(orAll(shorts.entry));
  const exitFor = (ids) => orAll(closes.filter(([id]) => !id || ids.has(id)).map((c) => c[1]).concat(exitsAll));
  spec.exit = expand(exitFor(longs.ids)); spec.short_exit = shorts.entry.length ? expand(exitFor(shorts.ids)) : "";
  // Pine reverses on an opposite entry; with longs only and no close, hold until... nothing: say so
  if (spec.entry && !spec.exit && !spec.short_entry) notes.push("No strategy.close found, so the long is held only while the entry condition is true. Add a sell rule if you meant to hold longer.");
  if (spec.entry === "true" || spec.short_entry === "true") notes.push("An entry without a condition buys on every bar; check the rule.");
  if (stop) spec.stop_loss = stop; if (tp) spec.take_profit = tp;
  if (!spec.entry && !spec.short_entry) throw new Error("No strategy.entry(...) found. The converter needs a strategy() script, not an indicator().");
  if (/request\.security|strategy\.position_size|barstate|timeframe\./.test(spec.entry + spec.exit + spec.short_entry + spec.short_exit))
    notes.push("The script uses things that can't be tested here (request.security, position_size, barstate or timeframe). Edit those rules below.");
  return { spec, notes };
}
function splitArgs(s) {   // split "a, f(b, c), d" at top-level commas
  const out = []; let depth = 0, cur = "", q = null;
  for (const ch of s) {
    if (q) { cur += ch; if (ch === q) q = null; continue; }
    if (ch === '"' || ch === "'") { q = ch; cur += ch; continue; }
    if (ch === "(" || ch === "[") depth++; if (ch === ")" || ch === "]") depth--;
    if (ch === "," && depth === 0) { out.push(cur.trim()); cur = ""; } else cur += ch;
  }
  if (cur.trim()) out.push(cur.trim()); return out;
}

// ---- plain words -> rules without the AI (used when the AI isn't reachable) ----------------------
function wordsToSpec(text) {
  const t = " " + text.toLowerCase().replace(/[“”]/g, '"') + " ", notes = [], spec = { built_from: "words", description: text.trim().slice(0, 300) };
  const stop = new Set(["RSI", "SMA", "EMA", "MA", "ATR", "VWAP", "MACD", "BB", "AND", "OR", "THE", "WHEN", "BUY", "SELL", "IF", "ETF", "US", "I", "A", "ON", "AT", "OF", "TO", "DAY", "ORB", "SL", "TP", "NOT", "HIGH", "LOW", "OPEN", "CLOSE"]);
  const syms = [...new Set((text.match(/\b[A-Z]{2,5}\b/g) || []).filter((w) => !stop.has(w)))];
  spec.symbols = syms.length ? syms : ["SPY"]; if (!syms.length) notes.push("No ticker found, so it uses SPY.");
  spec.timeframe = /\b1\s*-?\s*min|\bone[- ]minute|\bminute bars|\b1m\b/.test(t) ? "1m" : /\b5\s*-?\s*min|\b5m\b/.test(t) ? "5m" : /\b15\s*-?\s*min|\b15m\b/.test(t) ? "15m"
    : /\b30\s*-?\s*min|\b30m\b/.test(t) ? "30m" : /hour|\b1h\b|60\s*-?\s*min|intraday/.test(t) ? "1h" : "1d";
  const ma = (w) => (/ema|exponential/.test(w) ? "ema" : "sma");
  const [sell, buy] = (() => { const k = t.search(/\b(sell|exit|close (the )?position|get out|take profit when)\b/); return k > 0 ? [t.slice(k), t.slice(0, k)] : ["", t]; })();
  const ent = [], ex = [];
  let m;
  if ((m = buy.match(/rsi\s*\(?\s*(\d+)?\s*\)?[^.]*?(below|under|less than|<|drops? (?:below|under)|is under)\s*(\d+)/))) ent.push(`rsi(close, ${m[1] || 14}) < ${m[3]}`);
  else if ((m = buy.match(/rsi\s*\(?\s*(\d+)?\s*\)?[^.]*?(above|over|greater than|>)\s*(\d+)/))) ent.push(`rsi(close, ${m[1] || 14}) > ${m[3]}`);
  if ((m = sell.match(/rsi\s*\(?\s*(\d+)?\s*\)?[^.]*?(above|over|greater than|>|goes over|crosses above)\s*(\d+)/))) ex.push(`rsi(close, ${m[1] || (ent[0]?.match(/rsi\(close, (\d+)/) || [])[1] || 14}) > ${m[3]}`);
  else if ((m = sell.match(/rsi\s*\(?\s*(\d+)?\s*\)?[^.]*?(below|under|<)\s*(\d+)/))) ex.push(`rsi(close, ${m[1] || 14}) < ${m[3]}`);
  if (!ent.some((e) => e.startsWith("rsi")) && (m = buy.match(/rsi\s*\(?\s*(\d+)?\s*\)?\s*(?:dips?|oversold|pullbacks?)|(?:dips?|oversold|pullbacks?)[^.]*?rsi\s*\(?\s*(\d+)?/))) {
    const n = +(m[1] || m[2] || 2); ent.push(`rsi(close, ${n}) < ${n <= 3 ? 10 : 30}`); notes.push(`"Dip" read as RSI(${n}) below ${n <= 3 ? 10 : 30}.`);
    if (!ex.length) { ex.push(`rsi(close, ${n}) > ${n <= 3 ? 70 : 55}`); notes.push(`No sell rule given, so it sells when RSI(${n}) goes above ${n <= 3 ? 70 : 55}.`); } }
  if (/golden cross/.test(t)) { ent.push("crossover(sma(close, 50), sma(close, 200))"); ex.push("crossunder(sma(close, 50), sma(close, 200))"); }
  else if ((m = buy.match(/(\d+)\s*(?:\/|and|&|over|-)\s*(\d+)\s*(?:day |bar |period )?((?:simple |exponential )?(?:sma|ema|moving average|ma)s?)?[^.]*cross/)) || (m = buy.match(/cross[^.]*?(\d+)\s*(?:\/|and|&|-)\s*(\d+)\s*(?:day |bar )?((?:simple |exponential )?(?:sma|ema|moving average|ma))?/))) {
    const f = Math.min(+m[1], +m[2]), s = Math.max(+m[1], +m[2]), k = ma(m[3] || "");
    ent.push(`crossover(${k}(close, ${f}), ${k}(close, ${s}))`); if (!sell) ex.push(`crossunder(${k}(close, ${f}), ${k}(close, ${s}))`); }
  if ((m = buy.match(/(above|over)\s+(?:the\s+)?(\d+)[- ]?(?:day|bar|period|hour)?\s*((?:simple |exponential )?(?:sma|ema|moving average|ma))/))) ent.push(`close > ${ma(m[3])}(close, ${m[2]})`);
  if ((m = buy.match(/(below|under)\s+(?:the\s+)?(\d+)[- ]?(?:day|bar|period|hour)?\s*((?:simple |exponential )?(?:sma|ema|moving average|ma))/))) ent.push(`close < ${ma(m[3])}(close, ${m[2]})`);
  if ((m = sell.match(/(below|under)\s+(?:the\s+)?(\d+)[- ]?(?:day|bar|period|hour)?\s*((?:simple |exponential )?(?:sma|ema|moving average|ma))/))) ex.push(`close < ${ma(m[3])}(close, ${m[2]})`);
  if ((m = sell.match(/(above|over)\s+(?:the\s+)?(\d+)[- ]?(?:day|bar|period|hour)?\s*((?:simple |exponential )?(?:sma|ema|moving average|ma))/))) ex.push(`close > ${ma(m[3])}(close, ${m[2]})`);
  if ((m = buy.match(/(?:breaks? (?:out )?above|new|above)\s+(?:the\s+)?(?:(\d+)[- ]?(?:day|bar|hour|period)\s+)?high/))) ent.push(`close > highest(high, ${m[1] || 20})[1]`);
  if ((m = buy.match(/(?:drops? below|new|below|under)\s+(?:the\s+)?(?:(\d+)[- ]?(?:day|bar|hour|period)\s+)?low/))) ent.push(`close < lowest(low, ${m[1] || 10})[1]`);
  if ((m = sell.match(/(?:below|under)\s+(?:the\s+)?(?:(\d+)[- ]?(?:day|bar|hour|period)\s+)?low/))) ex.push(`close < lowest(low, ${m[1] || 10})[1]`);
  if ((m = sell.match(/(?:above|over)\s+(?:the\s+)?(?:(\d+)[- ]?(?:day|bar|hour|period)\s+)?high/))) ex.push(`close > highest(high, ${m[1] || 5})[1]`);
  if (spec.timeframe !== "1d") {
    if (/above (the )?vwap/.test(buy)) ent.push("close > vwap"); if (/below (the )?vwap/.test(buy)) ent.push("close < vwap");
    if (/below (the )?vwap/.test(sell)) ex.push("close < vwap"); if (/above (the )?vwap/.test(sell)) ex.push("close > vwap");
    if (/opening range|first (30|hour)/.test(buy)) { ent.push("time_of_day >= 600 and close > highest(high, 2)[1]"); notes.push("Opening range read as: after 10:00, close above the recent high."); }
  } else if (/vwap/.test(t)) notes.push("VWAP needs hourly or minute bars; pick one to use it.");
  if ((m = buy.match(/(?:after|on)\s+(\d+)\s+(?:down|red|losing) (?:days|bars)/))) ent.push(`falling(close, ${m[1]})`);
  if ((m = t.match(/stop[- ]?loss (?:of )?(\d+(?:\.\d+)?)\s*%|(\d+(?:\.\d+)?)\s*% stop/))) spec.stop_loss = +(m[1] || m[2]) / 100;
  if ((m = t.match(/take[- ]?profit (?:of |at )?(\d+(?:\.\d+)?)\s*%|(\d+(?:\.\d+)?)\s*% (?:profit|target)/))) spec.take_profit = +(m[1] || m[2]) / 100;
  if ((m = t.match(/(?:hold|for|max(?:imum)?|after)\s+(\d+)\s+(days|bars|hours)/))) { spec.max_bars = +m[1]; }
  if (/\bshort\b/.test(t) && ent.length && !/\bno short/.test(t)) notes.push("Shorts weren't set up automatically; add a short rule under 'Shorts, stops and holding time'.");
  spec.entry = ent.join(" and "); spec.exit = ex.join(" or ");
  if (!spec.entry) throw new Error("Couldn't pick out a buy rule. Try naming an indicator (RSI, moving average cross, breakout above the 20-day high, VWAP) or use the Parameters tab.");
  return { spec, notes };
}

// ---- builder UI ---------------------------------------------------------------------------------
const B = { ready: false, mode: "words", from: "", notes: [] };
const TEMPLATES = [
  ["RSI(2) dip", { name: "rsi2_dip", symbols: "SPY", timeframe: "1d", entry: "rsi(close, 2) < 10 and close > sma(close, 200)", exit: "rsi(close, 2) > 70" }],
  ["Golden cross", { name: "golden_cross", symbols: "SPY", timeframe: "1d", entry: "crossover(sma(close, 50), sma(close, 200))", exit: "crossunder(sma(close, 50), sma(close, 200))" }],
  ["20-day breakout", { name: "breakout_20", symbols: "QQQ", timeframe: "1d", entry: "close > highest(high, 20)[1]", exit: "close < lowest(low, 10)[1]" }],
  ["Hourly VWAP trend", { name: "vwap_trend_1h", symbols: "SPY, QQQ", timeframe: "1h", entry: "close > vwap and close > ema(close, 20)", exit: "close < vwap" }],
  ["5-min opening drive", { name: "opening_drive_5m", symbols: "SPY", timeframe: "5m", entry: "time_of_day >= 600 and time_of_day < 900 and close > session_open and close > vwap", exit: "close < vwap", stop: 0.5 }],
  ["Bollinger snap-back", { name: "bb_snapback", symbols: "IWM", timeframe: "1d", entry: "close < bb_lower(close, 20, 2) and close > sma(close, 200)", exit: "close > bb_basis(close, 20)" }],
];
const FIELDS = ["entry", "exit", "short_entry", "short_exit"];
function builderInit() {
  if (B.ready) { renderMine(); return; } B.ready = true;
  $("#b-mode").querySelectorAll("button").forEach((b) => (b.onclick = () => {
    B.mode = b.dataset.m; $("#b-mode").querySelectorAll("button").forEach((x) => x.setAttribute("aria-selected", x === b));
    document.querySelectorAll("[data-pane]").forEach((p) => (p.hidden = p.dataset.pane !== B.mode));
    if (B.mode === "params") $("#f-entry").focus(); }));
  $("#b-templates").innerHTML = "<span class='muted'>Start from:</span> " + TEMPLATES.map(([l], i) => `<button type="button" class="chipbtn" data-t="${i}">${esc(l)}</button>`).join("");
  $("#b-templates").querySelectorAll("button").forEach((b) => (b.onclick = () => { const t = TEMPLATES[+b.dataset.t][1];
    fillForm({ ...t, stop_loss: t.stop ? t.stop / 100 : null, description: "" }, "template: " + TEMPLATES[+b.dataset.t][0], []); }));
  $("#b-help").innerHTML = `<p class="muted">Prices: ${RULE.series.slice(0, 8).join(", ")}. Calendar: dayofweek (1 = Sunday), dayofmonth, month. Hourly and minute bars only: ${RULE.intradayOnly.join(", ")} (time_of_day is minutes after midnight New York, so 10:00 = 600).
    Previous bars: close[1]. Combine with and, or, not, + − × ÷, &lt; &gt; &lt;= &gt;= == !=. The <code>ta.</code> prefix from Pine is optional.</p>` +
    table([{ h: "Function", f: (r) => `<code>${r[0]}</code>` }, { h: "What it does", f: (r) => esc(r[1][2]) }], Object.entries(RULE.funcs));
  document.querySelectorAll("#view-build input, #view-build select").forEach((el) => el.addEventListener("input", builderCheck));
  $("#b-words-go").onclick = builderWords; $("#b-pine-go").onclick = builderPine;
  $("#b-send").onclick = builderSend;
  $("#b-copy").onclick = () => { const s = builderSpec(); copyText(JSON.stringify(s.spec, null, 2), $("#b-copy")); };
  builderCheck(); renderMine();
}
function fillForm(s, from, notes) {
  const v = (id, x) => ($(id).value = x == null ? "" : x);
  v("#f-name", s.name || ""); v("#f-symbols", Array.isArray(s.symbols) ? s.symbols.join(", ") : s.symbols || "SPY");
  const tf = { daily: "1d", hourly: "1h", "60m": "1h" }[s.timeframe] || s.timeframe || "1d"; if ([...$("#f-tf").options].some((o) => o.value === tf)) v("#f-tf", tf);
  FIELDS.forEach((k) => v("#f-" + k, s[k] || ""));
  v("#f-stop", s.stop_loss ? +(s.stop_loss * 100).toFixed(3) : ""); v("#f-tp", s.take_profit ? +(s.take_profit * 100).toFixed(3) : "");
  v("#f-maxbars", s.max_bars || ""); v("#f-size", s.size ? Math.round(s.size * 100) : 100); v("#f-desc", s.description || "");
  if (s.short_entry || s.short_exit || s.stop_loss || s.take_profit || s.max_bars) $("#f-more").open = true;
  B.from = s.built_from || ""; B.notes = notes || []; B.input = s.input || B.input || "";
  $("#b-from").textContent = from ? "· from " + from : "";
  builderCheck();
}
function builderSpec() {
  const num = (id) => { const x = $(id).value.trim(); return x === "" ? null : +x; };
  const spec = { name: $("#f-name").value.trim() || "", symbols: $("#f-symbols").value.split(/[\s,]+/).map((x) => x.trim().toUpperCase()).filter(Boolean),
    timeframe: $("#f-tf").value, size: Math.min(1, Math.max(0.05, (num("#f-size") ?? 100) / 100)), built_from: B.from || "parameters" };
  FIELDS.forEach((k) => { const x = $("#f-" + k).value.trim(); if (x) spec[k] = x; });
  const sl = num("#f-stop"), tp = num("#f-tp"), mb = num("#f-maxbars");
  if (sl) spec.stop_loss = +(sl / 100).toFixed(5); if (tp) spec.take_profit = +(tp / 100).toFixed(5); if (mb) spec.max_bars = Math.round(mb);
  const d = $("#f-desc").value.trim(); if (d) spec.description = d;
  if (B.input && B.from !== "parameters") spec.input = B.input.slice(0, 2500);
  const errs = [];
  if (!spec.symbols.length) errs.push("Add at least one ticker.");
  const bad = spec.symbols.filter((x) => !/^[A-Z][A-Z0-9.\-]{0,9}$/.test(x)); if (bad.length) errs.push(`Not a ticker: ${bad.join(", ")}`);
  if (spec.symbols.length > 30) errs.push("At most 30 tickers.");
  if (!spec.entry && !spec.short_entry) errs.push("Add a buy rule (or a short rule).");
  const fieldErr = {};
  FIELDS.forEach((k) => { if (!spec[k]) return; try { const names = ruleParse(spec[k]);
    const intra = [...names].filter((n) => RULE.intradayOnly.includes(n)); if (spec.timeframe === "1d" && intra.length) throw new Error(`'${intra[0]}' only works on hourly or minute bars`);
  } catch (e) { fieldErr[k] = e.message; } });
  if (sl != null && (sl <= 0 || sl >= 90)) errs.push("Stop loss must be between 0 and 90%.");
  if (tp != null && tp <= 0) errs.push("Take profit must be above 0%.");
  if (!spec.name) spec.name = (spec.symbols[0] || "my").toLowerCase() + "_" + (spec.timeframe) + "_" + (spec.entry || spec.short_entry || "").replace(/[^a-z0-9]+/gi, "_").slice(0, 24).toLowerCase();
  spec.name = spec.name.toLowerCase().replace(/[^a-z0-9]+/g, "_").replace(/^_+|_+$/g, "").replace(/^(user_)+/, "").slice(0, 40) || "strategy";
  return { spec, errs, fieldErr };
}
function plainRule(r) {
  return esc(r).replace(/\band\b/g, "<b>and</b>").replace(/\bor\b/g, "<b>or</b>");
}
function builderCheck() {
  const { spec, errs, fieldErr } = builderSpec();
  FIELDS.forEach((k) => { const m = $("#m-" + k); if (!m) return; const has = $("#f-" + k).value.trim();
    m.textContent = fieldErr[k] ? "✕ " + fieldErr[k] : has ? "✓ reads fine" : ""; m.className = fieldErr[k] ? "neg" : "pos";
    $("#f-" + k).classList.toggle("bad", !!fieldErr[k]); });
  const all = errs.concat(Object.entries(fieldErr).map(([k, e]) => `${{ entry: "Buy", exit: "Sell", short_entry: "Short", short_exit: "Cover" }[k]} rule: ${e}`));
  const tfName = { "1d": "daily", "1h": "hourly", "30m": "30-minute", "15m": "15-minute", "5m": "5-minute", "1m": "1-minute" }[spec.timeframe];
  $("#b-summary").innerHTML = `<div class="sumname">user_${esc(spec.name)}</div>
    <ul>${spec.entry ? `<li><b>Buy</b> ${esc(spec.symbols.join(", ") || "?")} on ${tfName} bars when ${plainRule(spec.entry)}</li>` : ""}
    ${spec.entry ? `<li><b>Sell</b> ${spec.exit ? "when " + plainRule(spec.exit) : "as soon as the buy rule stops being true"}</li>` : ""}
    ${spec.short_entry ? `<li><b>Short</b> when ${plainRule(spec.short_entry)}${spec.short_exit ? `, cover when ${plainRule(spec.short_exit)}` : ""}</li>` : ""}
    ${spec.stop_loss ? `<li>Stop loss ${pct(spec.stop_loss, 1)}</li>` : ""}${spec.take_profit ? `<li>Take profit ${pct(spec.take_profit, 1)}</li>` : ""}
    ${spec.max_bars ? `<li>Out after ${spec.max_bars} bars at most</li>` : ""}
    <li>Uses ${pct(spec.size, 0)} of its own $100k paper account${spec.symbols.length > 1 ? ", split equally across the tickers" : ""}${spec.timeframe !== "1d" ? ", flat by every close" : ""}</li></ul>
    <p class="muted">Signals are decided at each bar's close and filled at the next bar's open, with trading costs.${spec.timeframe !== "1d" ? " Intraday history: Alpaca data back to 2016 once keys are set, otherwise Yahoo (about 2 years hourly, 60 days for 5-30 minute, 7 days for 1-minute), so short histories wait in candidates until there's enough." : ""}</p>`;
  $("#b-errors").innerHTML = (all.length ? `<ul class="reasons">${all.map((e) => `<li>${esc(e)}</li>`).join("")}</ul>` : "") +
    (B.notes.length ? `<ul class="notes">${B.notes.map((n) => `<li>${esc(n)}</li>`).join("")}</ul>` : "");
  $("#b-send").disabled = all.length > 0;
  $("#b-json").textContent = JSON.stringify(spec, null, 2);
  return { spec, ok: !all.length };
}
async function builderWords() {
  const text = $("#b-words").value.trim(), msg = $("#b-words-msg"), btn = $("#b-words-go");
  if (!text) { msg.textContent = "Write a sentence or two first."; return; }
  btn.disabled = true; msg.textContent = "Reading it…"; B.input = text;
  try {
    const r = await api("build", { text });
    const s = r.spec || {}; s.built_from = "words"; if (!s.description) s.description = text.slice(0, 300);
    fillForm(s, "your words (AI)", s.notes ? [s.notes] : []); msg.textContent = "Done. Check the rules below, then send.";
  } catch (e) {
    try { const { spec, notes } = wordsToSpec(text); fillForm(spec, "your words (built-in reader)", notes);
      msg.textContent = (e.offline ? "The AI isn't connected here, so the built-in reader was used." : e.quota ? "Today's free AI allowance is used up, so the built-in reader was used."
        : "The AI didn't answer, so the built-in reader was used.") + " Check the rules below.";
    } catch (e2) { msg.textContent = e2.message; }
  } finally { btn.disabled = false; }
}
function builderPine() {
  const src = $("#b-pine").value, msg = $("#b-pine-msg");
  if (!src.trim()) { msg.textContent = "Paste a script first."; return; }
  try { B.input = src; const { spec, notes } = pineToSpec(src);
    spec.symbols = $("#f-symbols").value || "SPY"; spec.timeframe = $("#f-tf").value;
    fillForm(spec, "Pine Script", notes); msg.textContent = "Converted. Check the rules below, then send."; }
  catch (e) { msg.textContent = e.message; }
}
function builderSend() {
  const { spec, ok } = builderCheck(); if (!ok) return;
  const repo = DATA?.config?.repo;
  const body = `${spec.description || "Strategy built in the dashboard."}\n\nThe Auto Trader workflow reads the JSON below, checks it and queues it for testing.\n\n\`\`\`json\n${JSON.stringify(spec, null, 2)}\n\`\`\`\n`;
  if (!repo) { copyText(JSON.stringify(spec, null, 2), $("#b-copy")); $("#b-how").textContent = "This copy of the dashboard doesn't know the GitHub repo, so the JSON was copied instead. Run the 'Queue a strategy built in the dashboard' workflow on GitHub and paste it in."; return; }
  let url = `https://github.com/${repo}/issues/new?title=${encodeURIComponent("[strategy] user_" + spec.name)}&body=${encodeURIComponent(body)}`;
  if (url.length > 7800) { const s2 = { ...spec }; delete s2.input; url = `https://github.com/${repo}/issues/new?title=${encodeURIComponent("[strategy] user_" + spec.name)}&body=${encodeURIComponent(body.replace(JSON.stringify(spec, null, 2), JSON.stringify(s2, null, 2)))}`; }
  window.open(url, "_blank", "noopener");
  $("#b-how").innerHTML = `GitHub opened in a new tab. Press <b>Submit new issue</b> there and it's queued. The reply on the issue says when the pipeline has started. <a href="https://github.com/${esc(repo)}/issues?q=${encodeURIComponent('"[strategy]" in:title')}" target="_blank" rel="noopener">See sent strategies</a>.`;
}
function renderMine() {
  if (!DATA || !$("#b-mine")) return;
  const mine = (DATA.strategies || []).filter((s) => s.name.startsWith("user_"));
  $("#b-mine").innerHTML = mine.length ? table([
    { h: "Strategy", f: (s) => `<a href="#strategy=${encodeURIComponent(s.name)}" class="sopen" data-n="${esc(s.name)}">${esc(s.name)}</a><div class="reason">${esc(s.meta?.timeframe || "1d")} · ${esc((s.meta?.symbols || []).join(", "))}</div>` },
    { h: "Where", f: (s) => stagePill(s) }, { h: "Sharpe", num: 1, f: (s) => num(s.backtest?.sharpe) },
    { h: "vs SPY", num: 1, f: (s) => s.market ? `<span class="${cls(s.market.excess_total_return)}">${pct(s.market.excess_total_return, 0)}</span>` : "–" }], mine)
    : `<p class="empty">Nothing sent yet. Strategies you send show up here once the pipeline picks them up (names start with user_).</p>`;
  $("#b-mine").querySelectorAll("a.sopen").forEach((a) => (a.onclick = (e) => { e.preventDefault(); openStrategy(a.dataset.n); }));
}
function copyText(text, btn) {
  const done = () => { const t = btn.textContent; btn.textContent = "Copied"; setTimeout(() => (btn.textContent = t), 1400); };
  if (navigator.clipboard) navigator.clipboard.writeText(text).then(done, () => prompt("Copy this:", text)); else prompt("Copy this:", text);
}

// ---- AI chat ------------------------------------------------------------------------------------
// The browser finds the strategies a question is about (names, rule families, tickers, "best", "approved"...),
// loads their full results, and sends that as context to /api/chat (Workers AI). Without the AI it answers
// from the same data with a short built-in summary, so the chat always says something true.
const API_BASE = (location.pathname.includes("/dashboard/") ? "/" : new URL(".", location.href).pathname);
async function api(path, body) {
  if (window.DASHBOARD_DATA || location.protocol === "file:") { const e = new Error("offline"); e.offline = true; throw e; }
  let r;
  try { r = await fetch(API_BASE + "api/" + path, { method: "POST", headers: { "content-type": "application/json" }, body: JSON.stringify(body) }); }
  catch (x) { const e = new Error("offline"); e.offline = true; throw e; }
  const ct = r.headers.get("content-type") || "";
  if (!ct.includes("json")) { const e = new Error("offline"); e.offline = true; throw e; }
  const j = await r.json();
  if (!r.ok) { const e = new Error(j.error || "error " + r.status); e.offline = r.status === 503 || r.status === 404 || r.status === 405 || r.status === 501; e.quota = j.error === "quota"; throw e; }
  return j;
}
const CHAT = { log: [], busy: false, mode: null };
try { CHAT.log = JSON.parse(localStorage.getItem("at-chat") || "[]").slice(-30); } catch (e) {}
const norm = (s) => String(s || "").toLowerCase().replace(/[_\-]+/g, " ").replace(/[^a-z0-9. ]+/g, " ").replace(/\s+/g, " ").trim();
function chatFind(q) {
  const S = DATA.strategies || [], nq = " " + norm(q) + " ", words = nq.trim().split(" ").filter((w) => w.length > 2);
  const exact = S.filter((s) => nq.includes(" " + norm(s.name) + " ")).sort((a, b) => b.name.length - a.name.length);
  const scored = [];
  if (exact.length < 3) for (const s of S) {
    if (exact.includes(s)) continue;
    const nm = norm(s.name), toks = nm.split(" "), fam = norm(s.meta?.family || ""), syms = (s.meta?.symbols || []).map((x) => x.toLowerCase());
    let sc = 0;
    for (const w of words) { if (toks.includes(w)) sc += 2; else if (nm.includes(w)) sc += 1; if (fam.includes(w)) sc += 0.5; if (syms.includes(w)) sc += 1; }
    if (sc >= 3 || (sc >= 2 && toks.length <= 3)) scored.push([sc + (s.backtest?.sharpe || 0) * 0.3, s]);
  }
  scored.sort((a, b) => b[0] - a[0]);
  return exact.concat(scored.slice(0, 4).map((x) => x[1])).slice(0, 5);
}
async function fullOf(s) {
  if (!s.details || window.DASHBOARD_DATA) return s;
  const d = DETAIL.get(s.name); if (d && typeof d === "object") return { ...s, ...d };
  try { const full = await loadDetail(s); if (full && full.name) { DETAIL.set(s.name, full); return { ...s, ...full }; } } catch (e) {}
  return s;
}
const r4 = (x) => (typeof x === "number" ? Math.round(x * 10000) / 10000 : x);
function brief(s, full) {
  const b = s.backtest || {}, mc = s.monte_carlo || {}, m = s.meta || {}, o = {
    name: s.name, stage: s.stage, status: s.status, idea: (m.description || "").slice(0, 300), source: (m.source || "").slice(0, 160),
    symbols: m.symbols, timeframe: m.timeframe || "1d", tests_passed: s.tests, why_failed: (s.reasons || []).slice(0, 6),
    backtest: { sharpe: r4(b.sharpe), cagr: r4(b.cagr), max_drawdown: r4(b.max_drawdown), total_return: r4(b.total_return), trades: b.trades, years: r4(b.years), worst_day: r4(b.worst_day) },
    vs_spy: s.market ? { total_return: s.market.total_return, spy_total_return: s.market.bench_total_return, excess: s.market.excess_total_return, beats: s.market.beats, from: s.market.start, to: s.market.end } : null,
    monte_carlo: { profitable_pct: r4(mc.profitable_pct), within_drawdown_pct: r4(mc.within_dd_pct) }, black_day_passed: s.black_day?.passed,
    deflated_sharpe: r4(s.dsr), luck_flag: s.luck_flag || false, tested_at: s.tested_at,
  };
  if (full) {
    if (m.params && Object.keys(m.params).length) o.params = JSON.stringify(m.params).slice(0, 600);
    if (s.regime_perf && Object.keys(s.regime_perf).length) o.sharpe_by_market = Object.fromEntries(Object.entries(s.regime_perf).map(([k, v]) => [k, r4(v?.sharpe ?? v)]));
    if (s.yearly && Object.keys(s.yearly).length) o.yearly_returns = Object.fromEntries(Object.entries(s.yearly).map(([k, v]) => [k, r4(v)]));
    if (s.black_day && Object.keys(s.black_day).length > 1) o.black_day = JSON.stringify(s.black_day).slice(0, 500);
    if (s.forward) o.forward_test = JSON.stringify(s.forward).slice(0, 700);
    if (s.live) o.paper_results = s.live;
    if (s.history?.length) o.history = s.history.slice(-5);
    if (s.rundown) o.rundown = s.rundown.slice(0, 1500);
  }
  return o;
}
function overview() {
  const S = DATA.strategies || [], T = S.filter(tested), P = S.filter(passedAll), by = (st) => S.filter((s) => s.stage === st);
  const top = T.slice().sort((a, b) => (b.backtest?.sharpe ?? -9) - (a.backtest?.sharpe ?? -9)).slice(0, 12);
  const mt = DATA.multiple_testing || {}, th = DATA.config?.thresholds || {};
  const fails = {}; T.forEach((s) => (s.reasons || []).forEach((r) => { const k = r.split(":")[0]; fails[k] = (fails[k] || 0) + 1; }));
  const tf = {}; T.forEach((s) => { const k = s.meta?.timeframe || "1d"; tf[k] = (tf[k] || 0) + 1; });
  return {
    updated: DATA.generated, tested: T.length, passed_all_pre_paper_tests: P.length, waiting_in_candidates: by("candidates").length,
    forward_testing: by("forward_test").map((s) => s.name), approved: by("approved").map((s) => s.name), rejected: by("rejected").length,
    tested_by_bar_size: tf, most_common_failed_test: fails, pass_rules: th,
    luck_check: { trials: mt.trials, sharpe_luck_alone_can_reach: mt.sharpe_needed_to_beat_luck ?? mt.expected_max_sharpe },
    backlog: DATA.backlog, market_regime_now: DATA.account?.regime?.regime,
    paper_account: { equity: DATA.account?.account?.equity, simulated: DATA.account?.account?.simulated !== false },
    top_by_sharpe: top.map((s) => ({ name: s.name, stage: s.stage, sharpe: r4(s.backtest?.sharpe), cagr: r4(s.backtest?.cagr), max_dd: r4(s.backtest?.max_drawdown), passed: passedAll(s), luck_flag: s.luck_flag || false, timeframe: s.meta?.timeframe || "1d" })),
    passed: P.slice(0, 15).map((s) => s.name),
  };
}
async function chatContext(q, prev) {
  let hits = chatFind(q);
  // follow-ups ("why did it fail?") are about the strategy from the previous question
  if (!hits.length && prev && /\b(it|its|it's|this|that|they|them|those|these|both|same)\b/i.test(q)) hits = chatFind(prev);
  const full = await Promise.all(hits.map(fullOf));
  const ctx = { overview: overview(), strategies_asked_about: full.map((s) => brief(s, true)) };
  let txt = JSON.stringify(ctx);
  if (txt.length > 23000) { ctx.strategies_asked_about = full.map((s) => brief(s, false)); txt = JSON.stringify(ctx); }
  return { txt: txt.slice(0, 23500), hits: full };
}
function localAnswer(q, hits) {   // built-in answer straight from the data (no AI)
  const lines = [], o = overview(), lq = q.toLowerCase();
  if (hits.length) {
    for (const s of hits.slice(0, 3)) {
      const b = s.backtest || {}, mk = s.market;
      const where = s.stage === "approved" ? "approved" : s.stage === "forward_test" ? "forward testing on paper" : s.stage === "rejected" ? "rejected" : "waiting in candidates";
      lines.push(`**${s.name}** is ${where}. ${s.meta?.description || ""}`.trim());
      lines.push(`- Backtest: Sharpe ${num(b.sharpe)}, yearly return ${pct(b.cagr)}, worst drawdown ${pct(b.max_drawdown)}, ${b.trades ?? "–"} trades${mk ? `, total ${pct(mk.total_return, 0)} vs SPY ${pct(mk.bench_total_return, 0)}` : ""}.`);
      const t = s.tests || {}; lines.push(`- Tests: backtest ${t.backtest === true ? "passed" : t.backtest === false ? "failed" : "not run"}, Monte Carlo ${t.monte_carlo === true ? "passed" : t.monte_carlo === false ? "failed" : "not run"}, crash days ${t.black_day === true ? "passed" : t.black_day === false ? "failed" : "not run"}.`);
      if (s.reasons?.length) lines.push(`- Why it failed: ${s.reasons.slice(0, 3).join("; ")}.`);
      if (s.luck_flag) lines.push(`- Luck flag: the deflated Sharpe (${num(s.dsr)}) says this could be luck.`);
    }
  } else if (/best|top|highest|strongest|good/.test(lq)) {
    lines.push(`The strongest backtests so far (out of ${o.tested.toLocaleString()} tested):`);
    o.top_by_sharpe.slice(0, 6).forEach((s) => lines.push(`- **${s.name}**: Sharpe ${num(s.sharpe)}, drawdown ${pct(s.max_dd)}${s.passed ? ", passed every test" : ""}${s.luck_flag ? " (luck flag)" : ""}`));
  } else {
    lines.push(`${o.tested.toLocaleString()} strategies tested, ${o.passed_all_pre_paper_tests} passed every pre-paper test, ${o.forward_testing.length} forward testing, ${o.approved.length} approved.`);
    const f = Object.entries(o.most_common_failed_test).sort((a, b) => b[1] - a[1])[0]; if (f) lines.push(`The test most often failed is ${f[0]} (${f[1].toLocaleString()} times).`);
    lines.push("Ask about a strategy by name (for example one from the All strategies table) for its full results.");
  }
  return lines.join("\n");
}
function md(text) {   // tiny, safe markdown: escape first, then bold / code / bullets / paragraphs
  const out = []; let list = false;
  for (const raw of esc(text).split("\n")) {
    let l = raw.replace(/\*\*(.+?)\*\*/g, "<b>$1</b>").replace(/`([^`]+)`/g, "<code>$1</code>");
    const names = new Set((DATA?.strategies || []).map((s) => s.name));
    l = l.replace(/\b[a-z0-9]+(?:_[a-z0-9]+)+\b/g, (w) => (names.has(w) ? `<a href="#" class="sopen" data-n="${w}">${w}</a>` : w));
    if (/^\s*[-*•] /.test(l)) { if (!list) { out.push("<ul>"); list = true; } out.push("<li>" + l.replace(/^\s*[-*•] /, "") + "</li>"); continue; }
    if (/^\s*\d+[.)] /.test(l)) { if (!list) { out.push("<ul>"); list = true; } out.push("<li>" + l.replace(/^\s*\d+[.)] /, "") + "</li>"); continue; }
    if (list) { out.push("</ul>"); list = false; }
    if (l.trim()) out.push("<p>" + l + "</p>");
  }
  if (list) out.push("</ul>");
  return out.join("");
}
function chatRender() {
  const el = $("#chat-log");
  const wantsBuild = (q) => /^\s*(try|test|build|make|create|run|backtest|what if|could you try|can you (try|test))\b/i.test(q || "");
  el.innerHTML = CHAT.log.length ? CHAT.log.map((m, i) => `<div class="msg ${m.role}">${m.role === "user" ? `<p>${esc(m.content)}</p>` : md(m.content)}${m.note ? `<div class="mnote">${esc(m.note)}</div>` : ""}${m.role === "assistant" && m.q
      ? `<div class="mact"><button type="button" class="chipbtn tryvar ${wantsBuild(m.q) ? "hot" : ""}" data-i="${i}" title="Turn this question into rules in the Build a strategy tab">Try a variation</button>${m.base ? `<button type="button" class="chipbtn cmpq" data-n="${esc(m.base)}">${CMP.has(m.base) ? "✓" : "＋"} Compare</button>` : ""}</div>` : ""}</div>`).join("")
    + (CHAT.busy ? `<div class="msg assistant typing"><span></span><span></span><span></span></div>` : "")
    : `<div class="chat-empty"><b>Hi Jaylen.</b> I can see every tested strategy, its backtest, Monte Carlo, crash-day and paper results. Ask me anything about them.</div>`;
  el.querySelectorAll("a.sopen").forEach((a) => (a.onclick = (e) => { e.preventDefault(); openStrategy(a.dataset.n); }));
  el.querySelectorAll(".tryvar").forEach((b) => (b.onclick = () => { const m = CHAT.log[+b.dataset.i];
    tryVariation(m.q, (DATA.strategies || []).find((x) => x.name === m.base), b); }));
  el.querySelectorAll(".cmpq").forEach((b) => (b.onclick = () => { cmpToggle(b.dataset.n); chatRender(); renderNear(); }));
  el.scrollTop = el.scrollHeight;
  $("#chat-mode").textContent = CHAT.mode === "ai" ? "Answers by Workers AI (Llama 3.3), from this page's data." : CHAT.mode === "local" ? "AI not connected here: built-in answers from this page's data." : "";
}
function chatSuggest() {
  const S = DATA.strategies || [], top = S.filter((s) => tested(s) && s.name.length <= 28).sort((a, b) => (b.backtest?.sharpe ?? -9) - (a.backtest?.sharpe ?? -9))[0];
  const fwd = S.find((s) => s.stage === "forward_test");
  const q = ["Which strategies look best right now?", top && `Why didn't ${top.name} pass?`, fwd && `How is ${fwd.name} doing on paper?`,
    "What test do most strategies fail?", "Try buying QQQ hourly when RSI(2) is below 10 with a 1% stop"].filter(Boolean).slice(0, 4);
  $("#chat-suggest").innerHTML = q.map((x) => `<button type="button" class="chipbtn">${esc(x)}</button>`).join("");
  $("#chat-suggest").querySelectorAll("button").forEach((b) => (b.onclick = () => { $("#chat-in").value = b.textContent; chatAsk(); }));
}
async function chatAsk() {
  const inp = $("#chat-in"), q = inp.value.trim(); if (!q || CHAT.busy || !DATA) return;
  inp.value = ""; inp.style.height = "";
  const history = CHAT.log.slice(-6).map((m) => ({ role: m.role, content: m.content }));
  CHAT.log.push({ role: "user", content: q }); CHAT.busy = true; chatRender();
  let ans, note = "";
  const { txt, hits } = await chatContext(q, history.filter((m) => m.role === "user").slice(-1).map((m) => m.content).join(" "));
  try { const r = await api("chat", { question: q, context: txt, history }); ans = r.answer; CHAT.mode = "ai"; }
  catch (e) { ans = localAnswer(q, hits); CHAT.mode = "local";
    note = e.quota ? "Today's free AI allowance is used up (it resets at 00:00 UTC), so this is a built-in answer." : e.offline ? "" : "The AI didn't answer, so this is a built-in answer."; }
  CHAT.busy = false; CHAT.log.push({ role: "assistant", content: ans, note, q, base: hits[0]?.name || null }); CHAT.log = CHAT.log.slice(-30);
  try { localStorage.setItem("at-chat", JSON.stringify(CHAT.log)); } catch (e) {}
  chatRender();
}
let chatReady = false;
function chatInit() {
  if (chatReady) return; chatReady = true;
  $("#chat-form").onsubmit = (e) => { e.preventDefault(); chatAsk(); };
  const inp = $("#chat-in");
  inp.addEventListener("keydown", (e) => { if (e.key === "Enter" && !e.shiftKey) { e.preventDefault(); chatAsk(); } });
  inp.addEventListener("input", () => { inp.style.height = ""; inp.style.height = Math.min(160, inp.scrollHeight) + "px"; });
  $("#chat-clear").onclick = () => { CHAT.log = []; try { localStorage.removeItem("at-chat"); } catch (e) {} chatRender(); };
  chatSuggest(); chatRender();
  if (!window.DASHBOARD_DATA && location.protocol !== "file:")
    fetch(API_BASE + "api/health").then((r) => (r.headers.get("content-type") || "").includes("json") ? r.json() : null)
      .then((j) => { CHAT.mode = j && j.ai ? "ai" : "local"; chatRender(); }).catch(() => { CHAT.mode = "local"; chatRender(); });
  else { CHAT.mode = "local"; chatRender(); }
}
window.AutoTrader = { NET, data: () => DATA, selected: () => SEL };   // for checks from the browser console

// ---- closest to passing ---------------------------------------------------------------------------
const NEAR = { tf: "all" };
const tfGroup = (s) => { const t = s.meta?.timeframe || "1d"; return t === "1d" ? "daily" : t === "1h" || t === "30m" ? "hourly" : "minute"; };
function failedTests(s) { const t = s.tests || {}; return [["backtest", "Backtest"], ["monte_carlo", "Monte Carlo"], ["black_day", "Crash days"]].filter(([k]) => t[k] === false).map((x) => x[1]); }
function reasonKind(r) {
  if (!r) return "Other";
  if (/SPY|benchmark|market/i.test(r)) return "Doesn't beat SPY";
  if (/total return .*not positive|not positive/i.test(r)) return "Loses money";
  if (/Sharpe/i.test(r) && /Backtest/i.test(r)) return "Sharpe below 1";
  if (/trades/i.test(r)) return "Too few trades";
  if (/drawdown/i.test(r) && /Backtest/i.test(r)) return "Drawdown over 20%";
  if (/Monte Carlo/i.test(r)) return "Monte Carlo";
  if (/Black|crash|single day|day loss/i.test(r)) return "Crash days";
  if (/history|years/i.test(r)) return "Not enough history";
  return r.split(":")[0] || "Other";
}
function renderNear() {
  const el = $("#near-block"); if (!el || !DATA) return;
  const th = DATA.config?.thresholds?.backtest || {}, minS = th.min_sharpe || 1;
  const T = (DATA.strategies || []).filter((s) => tested(s) && !passedAll(s) && s.stage !== "forward_test" && s.stage !== "approved");
  const groups = { all: T.length, daily: 0, hourly: 0, minute: 0 }; T.forEach((s) => groups[tfGroup(s)]++);
  $("#near-tf").innerHTML = [["all", "All"], ["daily", "Daily"], ["hourly", "Hourly"], ["minute", "Minute"]]
    .map(([k, l]) => `<button type="button" role="tab" aria-selected="${NEAR.tf === k}" data-k="${k}">${l} <span class="muted">${groups[k].toLocaleString()}</span></button>`).join("");
  $("#near-tf").querySelectorAll("button").forEach((b) => (b.onclick = () => { NEAR.tf = b.dataset.k; renderNear(); }));
  const L = T.filter((s) => NEAR.tf === "all" || tfGroup(s) === NEAR.tf);
  // closeness: fewer failed tests first, then how near the Sharpe is to the bar, then return vs SPY
  const score = (s) => -failedTests(s).length * 10 + Math.min(1.2, (s.backtest?.sharpe ?? -1) / minS) * 3 + Math.max(-1, Math.min(1, s.market?.excess_cagr ?? -0.2)) ;
  const top = L.slice().sort((a, b) => score(b) - score(a)).slice(0, 15);
  const one = {}; L.forEach((s) => { const f = failedTests(s); if (f.length === 1) one[f[0]] = (one[f[0]] || 0) + 1; });
  const kinds = {}; L.forEach((s) => { const k = reasonKind((s.reasons || [])[0]); kinds[k] = (kinds[k] || 0) + 1; });
  const kmax = Math.max(1, ...Object.values(kinds));
  $("#near-sum").innerHTML = `<div class="nsum">${["Backtest", "Monte Carlo", "Crash days"].map((k) => `<div><b>${(one[k] || 0).toLocaleString()}</b><span>failed only the ${k.toLowerCase()} test</span></div>`).join("")}</div>
    <h4>What stops them first</h4><div class="kbars">${Object.entries(kinds).sort((a, b) => b[1] - a[1]).slice(0, 7).map(([k, n]) =>
      `<div class="kb"><span>${esc(k)}</span><div class="track"><div style="width:${(n / kmax) * 100}%"></div></div><b>${n.toLocaleString()}</b></div>`).join("")}</div>`;
  $("#near-list").innerHTML = table([
    { h: "Strategy", f: (s) => `<div class="sname">${esc(s.name)}</div><div class="reason">${esc(s.meta?.timeframe || "1d")} · ${esc((s.meta?.symbols || []).slice(0, 4).join(", "))}</div>` },
    { h: "Missed", f: (s) => failedTests(s).map((x) => `<span class="pill rej">${x}</span>`).join(" ") || "–" },
    { h: "Why", f: (s) => `<span class="reason">${esc((s.reasons || [])[0] || "")}</span>` },
    { h: "Sharpe", num: 1, f: (s) => num(s.backtest?.sharpe) }, { h: "Max DD", num: 1, f: (s) => pct(s.backtest?.max_drawdown) },
    { h: "vs SPY / yr", num: 1, f: (s) => s.market?.excess_cagr != null ? `<span class="${cls(s.market.excess_cagr)}">${(s.market.excess_cagr > 0 ? "+" : "") + pct(s.market.excess_cagr)}</span>` : "–" },
    { h: "", f: (s) => `<button type="button" class="chipbtn cmpadd" data-n="${esc(s.name)}">${CMP.has(s.name) ? "✓" : "＋"} Compare</button>` }], top, "Nothing tested in this group yet.");
  $("#near-list").querySelectorAll("tbody tr").forEach((tr, i) => { tr.classList.add("click"); tr.dataset.name = top[i].name;
    tr.onclick = (e) => { if (e.target.closest(".cmpadd")) return; openStrategy(top[i].name); }; });
  $("#near-list").querySelectorAll(".cmpadd").forEach((b) => (b.onclick = () => { cmpToggle(b.dataset.n); renderNear(); }));
}

// ---- compare 2-4 strategies ----------------------------------------------------------------------
const CMP = new Set();
let CMP_CLOSE = null;
const CMP_COLORS = ["--k1", "--k2", "--k3", "--k5"];
function cmpToggle(name) {
  if (CMP.has(name)) CMP.delete(name);
  else { if (CMP.size >= 4) CMP.delete(CMP.values().next().value); CMP.add(name); }
  renderCmpTray();
}
function renderCmpTray() {
  let tray = $("#cmp-tray");
  if (!tray) { tray = document.createElement("div"); tray.id = "cmp-tray"; tray.className = "cmp-tray"; document.body.appendChild(tray); }
  tray.hidden = CMP.size === 0;
  tray.innerHTML = `<span class="muted">Compare</span>${[...CMP].map((n, i) => `<span class="cchip"><i style="background:${css(CMP_COLORS[i])}"></i>${esc(n)}<button type="button" aria-label="Remove ${esc(n)}" data-n="${esc(n)}">✕</button></span>`).join("")}
    <button type="button" class="btn primary" id="cmp-go" ${CMP.size < 2 ? "disabled" : ""}>${CMP.size < 2 ? "Pick one more" : `Compare ${CMP.size}`}</button>`;
  tray.querySelectorAll(".cchip button").forEach((b) => (b.onclick = () => { cmpToggle(b.dataset.n); if (!$("#detail").classList.contains("hidden")) renderDetail(); renderNear(); }));
  const go = $("#cmp-go"); if (go) go.onclick = openCompare;
}
async function openCompare() {
  const el = $("#detail"), names = [...CMP];
  SEL = null; CMP_OPEN = true; el.classList.remove("hidden"); document.body.classList.add("modal-open");
  el.innerHTML = `<div class="modal" role="dialog" aria-modal="true" aria-label="Compare strategies"><div class="mhead"><h2>Compare ${names.length} strategies</h2><div class="spacer"></div><button class="btn" id="close">Close ✕</button></div>
    <div class="mbody"><div class="empty">Loading full results…</div></div></div>`;
  const close = () => { CMP_OPEN = false; el.classList.add("hidden"); document.body.classList.remove("modal-open"); renderCmpTray(); };
  $("#close").onclick = close; CMP_CLOSE = close; el.onclick = (e) => { if (e.target === el) close(); };
  const S = await Promise.all(names.map((n) => fullOf((DATA.strategies || []).find((x) => x.name === n) || { name: n })));
  const col = (i) => css(CMP_COLORS[i]);
  const rowsDef = [
    ["Where", (s) => stagePill(s)], ["Bar size", (s) => esc(s.meta?.timeframe || "1d")], ["Trades", (s) => esc((s.meta?.symbols || []).slice(0, 8).join(", "))],
    ["Sharpe", (s) => num(s.backtest?.sharpe)], ["Yearly return", (s) => pct(s.backtest?.cagr)], ["Worst drawdown", (s) => pct(s.backtest?.max_drawdown)],
    ["Total return", (s) => pct(s.backtest?.total_return, 0)], ["vs SPY per year", (s) => s.market?.excess_cagr != null ? (s.market.excess_cagr > 0 ? "+" : "") + pct(s.market.excess_cagr) : "–"],
    ["Number of trades", (s) => s.backtest?.trades ?? "–"], ["Worst day", (s) => pct(s.backtest?.worst_day)],
    ["Monte Carlo: profitable", (s) => pct(s.monte_carlo?.profitable_pct, 0)], ["Tests", (s) => `<span class="dots">${dot(s.tests?.backtest, "Backtest")}${dot(s.tests?.monte_carlo, "Monte Carlo")}${dot(s.tests?.black_day, "Crash days")}</span>`],
    ["Luck check (deflated Sharpe)", (s) => s.dsr != null ? num(s.dsr) + (s.luck_flag ? ' <span class="flag">▲</span>' : "") : "–"],
    ["Main reason", (s) => `<span class="reason">${esc(passedAll(s) ? "Passed" : (s.reasons || [])[0] || "")}</span>`]];
  const regs = Object.keys(REG_LABEL);
  const body = el.querySelector(".mbody");
  body.innerHTML = `<div class="scroll"><table class="cmp"><thead><tr><th></th>${S.map((s, i) => `<th><i class="cdot" style="background:${col(i)}"></i><a href="#" class="sopen" data-n="${esc(s.name)}">${esc(s.name)}</a></th>`).join("")}</tr></thead><tbody>
    ${rowsDef.map(([l, f]) => `<tr><td class="muted">${l}</td>${S.map((s) => `<td>${f(s)}</td>`).join("")}</tr>`).join("")}
    ${regs.map((r) => `<tr><td class="muted">Sharpe in ${REG_LABEL[r].toLowerCase()} markets</td>${S.map((s) => { const v = s.regime_perf?.[r]; const x = v && typeof v === "object" ? v.sharpe : v; return `<td>${num(x)}</td>`; }).join("")}</tr>`).join("")}
    </tbody></table></div>
    <h3 class="sec">Growth of $1 over each backtest</h3><div id="cmp-eq" class="chart"></div>
    <p class="muted" id="cmp-note"></p>`;
  body.querySelectorAll("a.sopen").forEach((a) => (a.onclick = (e) => { e.preventDefault(); openStrategy(a.dataset.n); }));
  // one date axis: every date any of them has; each line starts at 1 on its own first date
  const withEq = S.filter((s) => s.equity?.dates?.length);
  const dates = [...new Set(withEq.flatMap((s) => s.equity.dates))].sort();
  const series = S.map((s, i) => { if (!s.equity?.dates?.length) return null; const m = new Map(s.equity.dates.map((d, j) => [d, s.equity.values[j]])); const v0 = s.equity.values[0] || 1;
    let last = null; return { name: s.name, color: col(i), values: dates.map((d) => { if (m.has(d)) last = m.get(d) / v0; return d < s.equity.dates[0] ? null : last; }) }; }).filter(Boolean);
  if (series.length) lineChart($("#cmp-eq"), { dates, series, fmt: (v) => "$" + num(v, 2) });
  else $("#cmp-eq").innerHTML = '<div class="empty">No equity curves in this copy of the dashboard.</div>';
  $("#cmp-note").textContent = (S.length - withEq.length ? `${S.length - withEq.length} of them have no saved curve here. ` : "") + "Each line starts at $1 on its own first backtest day.";
}

// ---- "try a variation": turn a chat question into builder rules -----------------------------------
async function tryVariation(q, base, btn) {
  if (btn) { btn.disabled = true; btn.textContent = "Building rules…"; }
  const desc = base ? `${q}\n\nStart from this existing strategy: ${base.name}: ${base.meta?.description || ""} (trades ${(base.meta?.symbols || []).join(", ")}, ${base.meta?.timeframe || "daily"} bars).` : q;
  let spec, notes = [], from;
  try { const r = await api("build", { text: desc }); spec = r.spec || {}; if (spec.notes) notes.push(spec.notes); from = "the chat (AI)"; }
  catch (e) { try { let o; try { o = wordsToSpec(q); } catch (e1) { o = wordsToSpec(desc); }   // the question's own tickers and rules first
      spec = o.spec; notes = o.notes; from = "the chat (built-in reader)"; }
    catch (e2) { if (btn) { btn.disabled = false; btn.textContent = "Couldn't turn that into rules"; } return; } }
  spec.built_from = "words"; if (!spec.description) spec.description = q.slice(0, 300);
  if (base) notes.unshift(`Based on ${base.name}. The original's exact rule isn't copied; check the rules match what you meant.`);
  location.hash = "#build"; builderInit();
  B.input = desc; fillForm(spec, from, notes);
  if (btn) { btn.disabled = false; btn.textContent = "Try a variation"; }
}
window.AutoTrader.compare = (names) => { names.forEach((n) => CMP.add(n)); renderCmpTray(); return openCompare(); };
}

