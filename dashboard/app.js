/* Auto Trader dashboard: reads ../state/dashboard.json (written by `python -m autotrader dashboard`). */
const $ = (s) => document.querySelector(s);
const pct = (x, d = 1) => (x == null || isNaN(x) ? "–" : (x * 100).toFixed(d) + "%");
const num = (x, d = 2) => (x == null || isNaN(x) ? "–" : Number(x).toFixed(d));
const usd = (x) => (x == null ? "–" : x.toLocaleString(undefined, { style: "currency", currency: "USD", maximumFractionDigits: 0 }));
const cls = (x) => (x > 0 ? "pos" : x < 0 ? "neg" : "");
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const STAGES = [["candidates", "Candidates"], ["forward_test", "Forward test"], ["approved", "Approved"], ["rejected", "Rejected"]];
const LABEL = { backtest: "Backtest", monte_carlo: "Monte Carlo", black_day: "Black day" };
let DATA = null, SEL = null;

// ---- theme toggle -------------------------------------------------------
$("#theme").onclick = () => {
  const cur = document.documentElement.dataset.theme ||
    (matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  document.documentElement.dataset.theme = cur === "dark" ? "light" : "dark";
  try { localStorage.theme = document.documentElement.dataset.theme; } catch (e) {}
  if (DATA) render();
};
try { if (localStorage.theme) document.documentElement.dataset.theme = localStorage.theme; } catch (e) {}
const css = (v) => getComputedStyle(document.body).getPropertyValue(v).trim();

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

// ---- render -----------------------------------------------------------------
function render() {
  const d = DATA, acct = d.account?.account || {}, kill = d.kill || {};
  const reg = d.account?.regime?.regime || "unknown";
  $("#badges").innerHTML = [
    `<span class="badge ${d.config.paper ? "good" : "warn"}">${d.config.paper ? "● Paper trading" : "▲ LIVE"}</span>`,
    kill.killed ? `<span class="badge bad">■ Kill switch ON: ${esc(kill.reason)}</span>` : `<span class="badge good">✓ Trading enabled</span>`,
    acct.simulated !== false ? `<span class="badge warn">▲ No Alpaca keys yet (simulated)</span>` : "",
    `<span class="badge">Regime: ${esc(reg.replace("_", " · "))}</span>`].join("");
  $("#updated").textContent = "Updated " + new Date(d.generated).toLocaleString();

  const by = Object.fromEntries(STAGES.map(([k]) => [k, d.strategies.filter((s) => s.stage === k)]));
  const dayPL = acct.equity && acct.last_equity ? acct.equity / acct.last_equity - 1 : null;
  $("#kpis").innerHTML = [
    ["Account equity", usd(acct.equity), acct.simulated !== false ? "simulated until keys are added" : "Alpaca paper"],
    ["Today", pct(dayPL, 2), dayPL == null ? "" : usd(acct.equity - acct.last_equity)],
    ["Candidates", by.candidates.length, "waiting to be tested"],
    ["Forward testing", by.forward_test.length, "up to 2 months on paper"],
    ["Approved", by.approved.length, "used by the combiner"],
    ["Rejected", by.rejected.length, "failed a test"],
  ].map(([l, v, s]) => `<div class="kpi"><div class="label">${l}</div><div class="value">${v}</div><div class="sub">${s}</div></div>`).join("");

  const eh = d.equity_history || [];
  $("#acct-note").textContent = eh.length ? "" : "Starts recording after the first trading run with Alpaca keys.";
  lineChart($("#acct-chart"), { dates: eh.map((e) => e.date), series: [{ name: "Equity", values: eh.map((e) => e.equity), color: css("--series-1") }] });

  $("#board").innerHTML = STAGES.map(([k, label]) => `<div class="col"><h3><span>${label}</span><span class="muted">${by[k].length}</span></h3>` +
    (by[k].map(card).join("") || '<div class="empty">None</div>') + `</div>`).join("");
  document.querySelectorAll(".scard").forEach((c) => { c.onclick = () => openStrategy(c.dataset.name);
    c.onkeydown = (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openStrategy(c.dataset.name); } }; });
  renderCompare(d);
  renderDetail();

  const pos = Object.entries(d.account?.positions || {}).map(([s, p]) => ({ s, ...p }));
  $("#positions").innerHTML = table([
    { h: "Symbol", f: (r) => r.s }, { h: "Qty", num: 1, f: (r) => num(r.qty, 0) },
    { h: "Value", num: 1, f: (r) => usd(r.market_value) }, { h: "Unrealized", num: 1, f: (r) => usd(r.unrealized_pl), cls: (r) => cls(r.unrealized_pl) },
    { h: "%", num: 1, f: (r) => pct(r.unrealized_plpc), cls: (r) => cls(r.unrealized_plpc) }], pos, "No open positions.");

  const al = d.account?.last_run?.allocation || {};
  const arows = Object.entries(al.weights || {}).map(([n, w]) => ({ n, w }));
  $("#alloc").innerHTML = `<div class="muted">Regime: ${esc(al.regime || reg)}</div>` +
    table([{ h: "Strategy", f: (r) => esc(r.n) }, { h: "Weight", num: 1, f: (r) => pct(r.w) }], arows,
      "The combiner starts once strategies are approved.") +
    Object.entries(al.benched || {}).map(([n, why]) => `<div class="badge bad" style="margin-top:6px">Benched ${esc(n)}: ${esc(why)}</div>`).join("") +
    (al.notes || []).map((x) => `<div class="muted">${esc(x)}</div>`).join("");

  $("#orders").innerHTML = table([
    { h: "Time", f: (r) => esc((r.submitted_at || "").slice(0, 16).replace("T", " ")) }, { h: "Symbol", f: (r) => r.symbol },
    { h: "Side", f: (r) => r.side }, { h: "Qty", num: 1, f: (r) => num(r.qty, 0) },
    { h: "Fill", num: 1, f: (r) => (r.filled_avg_price ? "$" + num(r.filled_avg_price) : "–") }, { h: "Status", f: (r) => esc(r.status) }],
    d.account?.orders || [], "No orders yet.");

  const rk = d.config.risk;
  $("#risk").innerHTML = table([{ h: "Rule", f: (r) => r[0] }, { h: "Setting", num: 1, f: (r) => r[1] }], [
    ["Daily loss limit (halts + flattens)", pct(rk.daily_loss_limit_pct)], ["Max position per symbol", pct(rk.max_position_pct, 0)],
    ["Max gross exposure", pct(rk.max_gross_exposure, 0)], ["Kill switch", kill.killed ? "ON" : "off"],
    ["Live trading", d.config.paper ? "disabled (paper only)" : "ENABLED"]]) +
    (d.account?.last_run?.notes || []).map((x) => `<div class="muted">${esc(x)}</div>`).join("");

  $("#research").innerHTML = table([
    { h: "Date", f: (r) => esc(r.date) }, { h: "Idea", f: (r) => `<b>${d.strategies.some((x) => x.name === r.name) ? `<a href="#strategy=${encodeURIComponent(r.name)}" class="sopen" data-name="${esc(r.name)}">${esc(r.name)}</a>` : esc(r.name)}</b><div class="muted">${esc(r.summary || "")}</div>` },
    { h: "Source", f: (r) => (r.url ? `<a href="${esc(r.url)}" target="_blank" rel="noopener">${esc(r.source || "link")}</a>` : esc(r.source || "")) },
    { h: "Outcome", f: (r) => esc(r.status || "") }], d.research || [], "The daily research run will log ideas here.");
  const bl = d.backlog || {}, mt = d.multiple_testing || {};
  const blTotal = Object.values(bl).reduce((a, b) => a + b, 0);
  if (blTotal) {
    $("#research").insertAdjacentHTML("afterbegin", `<div class="muted" style="margin-bottom:8px">Backlog: ${blTotal} ideas · ` +
      Object.entries(bl).map(([k, v]) => `${v} ${esc(k)}`).join(" · ") +
      (mt.trials ? ` · ${mt.trials} strategies tried so far; a backtest Sharpe near ${mt.sharpe_needed_to_beat_luck} is expected from luck alone` : "") +
      (mt.flagged?.length ? ` · <b>luck warning on ${mt.flagged.map(esc).join(", ")}</b>` : "") + `</div>`);
  }

  document.querySelectorAll("a.sopen").forEach((a) => (a.onclick = (e) => { e.preventDefault(); openStrategy(a.dataset.name); }));

  $("#reports").innerHTML = (d.reports || []).length ? `<ul>${d.reports.map((r) => `<li><a href="../reports/${encodeURIComponent(r)}">${esc(r)}</a></li>`).join("")}</ul>`
    : '<div class="empty">The first rundown arrives at a strategy&rsquo;s 3-week review.</div>';
}

function card(s) {
  const b = s.backtest || {}, t = s.tests || {};
  let extra = "";
  if (s.stage === "forward_test" && s.forward) {
    const st = new Date(s.forward.start), en = new Date(s.forward.end), now = new Date();
    const p = Math.max(0, Math.min(1, (now - st) / (en - st)));
    const cps = s.forward.checkpoints || {};
    const cp = (k, lbl) => (cps[k] ? `${lbl} ${cps[k].passed ? "✓" : "✗"}` : `${lbl} …`);
    extra = `<div class="row"><span>Live ${pct(s.live?.return, 2)}</span><span>ends ${esc(s.forward.end)}</span></div><div class="progress"><div style="width:${p * 100}%"></div></div>` +
      `<div class="muted">${cp("day3", "3-day")} · ${cp("week3", "3-week")} · ${cp("month2", "2-month")}${s.forward_warning ? " · <b>3-day check failed</b>" : ""}</div>`;
  }
  if (s.stage === "approved" && s.live) extra = `<div class="row"><span>Live ${pct(s.live.return, 2)}</span><span>DD ${pct(s.live.max_drawdown)}</span></div>`;
  return `<div class="scard ${SEL === s.name ? "sel" : ""}" data-name="${esc(s.name)}" role="button" tabindex="0" title="Click for full test results"><div class="nm">${esc(s.name)}</div>
    <div class="row"><span>Sharpe ${num(b.sharpe)}</span><span>CAGR ${pct(b.cagr)}</span><span>DD ${pct(b.max_drawdown)}</span><span>${b.trades ?? "–"} trades</span></div>
    <div class="tests">${Object.keys(LABEL).map((k) => badge(t[k], LABEL[k])).join("")}</div>${extra}<div class="more">See all test results →</div></div>`;
}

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

function openStrategy(name) { SEL = name; history.replaceState(null, "", name ? "#strategy=" + encodeURIComponent(name) : location.pathname + location.search); render(); }
addEventListener("keydown", (e) => {
  if (!SEL) return;
  if (e.key === "Escape") openStrategy(null);
  if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
    const L = DATA.strategies, i = L.findIndex((x) => x.name === SEL);
    openStrategy(L[(i + (e.key === "ArrowRight" ? 1 : L.length - 1)) % L.length].name);
  }
});

function renderDetail() {
  const el = $("#detail"), s = DATA.strategies.find((x) => x.name === SEL);
  if (!s) { el.classList.add("hidden"); document.body.classList.remove("modal-open"); return; }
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
    <div class="tiles">${TESTS.map(tile).join("")}</div>

    <section id="sec-backtest"><h3 class="sec">1 · Backtest ${verdict(testState(s, "backtest"))}</h3>
    <div class="dgrid">
      <div><h4>Equity vs SPY ($${DATA.config.capital.toLocaleString()} start, after costs)</h4>${legend([["Strategy", c1], ["SPY buy & hold", cb, 1]])}<div id="d-eq" class="chart"></div>
        <h4>Drawdown</h4><div id="d-dd" class="chart small"></div></div>
      <div><h4>Numbers vs pass rules</h4>${table(kv, [
        ["Total return", pct(b.total_return), "> " + pct(th.backtest.min_total_return, 0), b.total_return > th.backtest.min_total_return],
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
  } else $("#d-mc").innerHTML = '<div class="empty">Runs after the first backtest.</div>';
  if (s.live_history?.length) lineChart($("#d-live"), { dates: s.live_history.map((h) => h.date), series: [{ name: "Sleeve equity", values: s.live_history.map((h) => h.equity), color: c1 }] });
}

function yearBars(y) {
  const rows = Object.entries(y); if (!rows.length) return '<div class="empty">No data yet.</div>';
  const mx = Math.max(...rows.map(([, v]) => Math.abs(v)), 1e-9);
  return `<div class="ybars">${rows.map(([yr, v]) => `<div class="yb"><span>${esc(yr)}</span><div class="track"><div class="bar ${v < 0 ? "n" : "p"}" style="width:${(Math.abs(v) / mx) * 50}%;${v < 0 ? "right:50%" : "left:50%"}"></div></div><span class="num ${cls(v)}">${pct(v)}</span></div>`).join("")}</div>`;
}

function renderCompare(d) {
  const L = d.strategies.slice().sort((a, b) => (b.backtest?.sharpe ?? -9) - (a.backtest?.sharpe ?? -9));
  const t = (s, k) => { const v = testState(s, k); return v === true ? '<span class="pos">✓</span>' : v === false ? '<span class="neg">✕</span>' : v === "running" ? "●" : '<span class="muted">○</span>'; };
  $("#compare").innerHTML = table([
    { h: "Strategy", f: (s) => `<b>${esc(s.name)}</b><div class="muted">${esc(s.stage.replace("_", " "))}</div>` },
    { h: "Sharpe", num: 1, f: (s) => num(s.backtest?.sharpe) }, { h: "CAGR", num: 1, f: (s) => pct(s.backtest?.cagr) },
    { h: "Max DD", num: 1, f: (s) => pct(s.backtest?.max_drawdown) }, { h: "Trades", num: 1, f: (s) => s.backtest?.trades ?? "–" },
    ...TESTS.map(([k, l]) => ({ h: l, f: (s) => t(s, k) })),
    { h: "Main reason", f: (s) => `<span class="muted">${esc((s.reasons || [])[0] || "")}</span>` }], L, "No strategies yet.");
  document.querySelectorAll("#compare tbody tr").forEach((tr, j) => { tr.className = "click"; tr.tabIndex = 0; tr.title = "Open full results";
    tr.onclick = () => openStrategy(L[j].name); tr.onkeydown = (e) => { if (e.key === "Enter") openStrategy(L[j].name); }; });
}

const load = (u) => fetch(u, { cache: "no-store" }).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
let SRC = "../state/dashboard.json";
(window.DASHBOARD_DATA ? Promise.resolve(window.DASHBOARD_DATA) : load(SRC).catch(() => load((SRC = "dashboard.json"))))
  .then((d) => { DATA = d; const h = decodeURIComponent((location.hash.match(/strategy=([^&]+)/) || [])[1] || ""); if (h) SEL = h; render(); addEventListener("resize", () => render());
    // Hosted / served copies pick up new data on their own every 5 minutes (snapshots stay fixed).
    if (!window.DASHBOARD_DATA) setInterval(() => { if (document.hidden) return;
      load(SRC).then((n) => { if (n.generated !== DATA.generated) { DATA = n; render(); } }).catch(() => {}); }, 5 * 60 * 1000); })
  .catch((e) => { $("main").innerHTML = `<div class="card">Could not load state/dashboard.json (${esc(e.message)}). Run <code>python -m autotrader pipeline</code> first.</div>`; });
