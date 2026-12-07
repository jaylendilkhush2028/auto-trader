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
    ["Forward testing", by.forward_test.length, "3 weeks on paper"],
    ["Approved", by.approved.length, "used by the combiner"],
    ["Rejected", by.rejected.length, "failed a test"],
  ].map(([l, v, s]) => `<div class="kpi"><div class="label">${l}</div><div class="value">${v}</div><div class="sub">${s}</div></div>`).join("");

  const eh = d.equity_history || [];
  $("#acct-note").textContent = eh.length ? "" : "Starts recording after the first trading run with Alpaca keys.";
  lineChart($("#acct-chart"), { dates: eh.map((e) => e.date), series: [{ name: "Equity", values: eh.map((e) => e.equity), color: css("--series-1") }] });

  $("#board").innerHTML = STAGES.map(([k, label]) => `<div class="col"><h3><span>${label}</span><span class="muted">${by[k].length}</span></h3>` +
    (by[k].map(card).join("") || '<div class="empty">None</div>') + `</div>`).join("");
  document.querySelectorAll(".scard").forEach((c) => (c.onclick = () => { SEL = c.dataset.name; render(); $("#detail").scrollIntoView({ behavior: "smooth" }); }));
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
    { h: "Date", f: (r) => esc(r.date) }, { h: "Idea", f: (r) => `<b>${esc(r.name)}</b><div class="muted">${esc(r.summary || "")}</div>` },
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

  $("#reports").innerHTML = (d.reports || []).length ? `<ul>${d.reports.map((r) => `<li><a href="../reports/${encodeURIComponent(r)}">${esc(r)}</a></li>`).join("")}</ul>`
    : '<div class="empty">The first rundown arrives 3 weeks after a strategy starts forward testing.</div>';
}

function card(s) {
  const b = s.backtest || {}, t = s.tests || {};
  let extra = "";
  if (s.stage === "forward_test" && s.forward) {
    const st = new Date(s.forward.start), en = new Date(s.forward.end), now = new Date();
    const p = Math.max(0, Math.min(1, (now - st) / (en - st)));
    extra = `<div class="row"><span>Live ${pct(s.live?.return, 2)}</span><span>ends ${esc(s.forward.end)}</span></div><div class="progress"><div style="width:${p * 100}%"></div></div>`;
  }
  if (s.stage === "approved" && s.live) extra = `<div class="row"><span>Live ${pct(s.live.return, 2)}</span><span>DD ${pct(s.live.max_drawdown)}</span></div>`;
  return `<div class="scard ${SEL === s.name ? "sel" : ""}" data-name="${esc(s.name)}"><div class="nm">${esc(s.name)}</div>
    <div class="row"><span>Sharpe ${num(b.sharpe)}</span><span>CAGR ${pct(b.cagr)}</span><span>DD ${pct(b.max_drawdown)}</span><span>${b.trades ?? "–"} trades</span></div>
    <div class="tests">${Object.keys(LABEL).map((k) => badge(t[k], LABEL[k])).join("")}</div>${extra}</div>`;
}

function renderDetail() {
  const el = $("#detail"), s = DATA.strategies.find((x) => x.name === SEL);
  if (!s) { el.classList.add("hidden"); return; }
  el.classList.remove("hidden");
  const b = s.backtest || {}, mc = s.monte_carlo || {}, bd = s.black_day || {}, th = DATA.config.thresholds;
  const c1 = css("--series-1"), cb = css("--bench");
  el.innerHTML = `<div class="card-head"><h2>${esc(s.name)}</h2><span class="badge">${esc(s.stage.replace("_", " "))}</span>
      <span class="muted">${esc(s.status)}</span><div class="spacer"></div><button class="btn" id="close">Close</button></div>
    <div>${esc(s.meta.description)}</div><div class="muted">Source: ${esc(s.meta.source)}</div>
    ${s.reasons?.length ? `<ul class="reasons">${s.reasons.map((r) => `<li>${esc(r)}</li>`).join("")}</ul>` : ""}
    <div class="dgrid">
      <div><h3>Backtest equity vs SPY ($${DATA.config.capital.toLocaleString()} start)</h3>${legend([["Strategy", c1], ["SPY buy & hold", cb, 1]])}<div id="d-eq" class="chart"></div></div>
      <div><h3>Monte Carlo: ${mc.simulations || 0} resampled paths (5–95% band, median)</h3>${legend([["Median path", c1], ["5–95% range", css("--fan2")]])}<div id="d-mc" class="chart"></div></div>
      <div><h3>Drawdown</h3><div id="d-dd" class="chart small"></div></div>
      <div><h3>Key numbers vs pass rules</h3>${table([{ h: "Metric", f: (r) => r[0] }, { h: "Result", num: 1, f: (r) => r[1] }, { h: "Rule", num: 1, f: (r) => r[2] }, { h: "", f: (r) => r[3] === undefined ? "" : r[3] ? '<span class="pos">✓ pass</span>' : '<span class="neg">✕ fail</span>' }], [
        ["Total return", pct(b.total_return), "> 0%", b.total_return > th.backtest.min_total_return],
        ["CAGR", pct(b.cagr), ""], ["Sharpe", num(b.sharpe), "≥ " + th.backtest.min_sharpe, b.sharpe >= th.backtest.min_sharpe],
        ["Max drawdown", pct(b.max_drawdown), "≤ " + pct(th.backtest.max_drawdown, 0), -b.max_drawdown <= th.backtest.max_drawdown],
        ["Trades", b.trades ?? "–", "≥ " + th.backtest.min_trades, b.trades >= th.backtest.min_trades],
        ["Win rate", pct(b.win_rate), ""], ["Profit factor", num(b.profit_factor), ""], ["Years tested", b.years ?? "–", ""],
        ["MC runs profitable", pct(mc.profitable_pct, 0), "≥ " + pct(th.monte_carlo.min_profitable_pct, 0), mc.profitable_pct >= th.monte_carlo.min_profitable_pct],
        ["MC runs within DD limit", pct(mc.within_dd_pct, 0), "≥ " + pct(th.monte_carlo.min_within_dd_pct, 0), mc.within_dd_pct >= th.monte_carlo.min_within_dd_pct],
        ["MC 95th-pct drawdown", pct(mc.dd_p95), ""]])}</div>
      <div><h3>Black-day test</h3>${table([{ h: "Event", f: (r) => esc(r.name) }, { h: "Worst day", num: 1, f: (r) => r.covered ? pct(r.worst_day) : "not covered", cls: (r) => cls(r.worst_day) },
        { h: "Whole event", num: 1, f: (r) => r.covered ? pct(r.window_return) : "", cls: (r) => cls(r.window_return) },
        { h: "", f: (r) => !r.covered ? "" : (-r.worst_day <= th.black_day.max_single_day_loss && -r.window_return <= th.black_day.max_window_loss) ? '<span class="pos">✓</span>' : '<span class="neg">✕</span>' }], bd.events || [])}</div>
      <div><h3>Performance by market regime (used by the combiner)</h3>${table([{ h: "Regime", f: (r) => r[0].replace("_", " · ") }, { h: "Days", num: 1, f: (r) => r[1].days },
        { h: "Sharpe", num: 1, f: (r) => num(r[1].sharpe), cls: (r) => cls(r[1].sharpe) }, { h: "Ann. return", num: 1, f: (r) => pct(r[1].ann_return), cls: (r) => cls(r[1].ann_return) }], Object.entries(s.regime_perf || {}))}
        <h3>Returns by year</h3>${table([{ h: "Year", f: (r) => r[0] }, { h: "Return", num: 1, f: (r) => pct(r[1]), cls: (r) => cls(r[1]) }], Object.entries(s.yearly || {}).reverse())}</div>
      ${s.live_history?.length ? `<div><h3>Forward test / live paper equity</h3><div id="d-live" class="chart small"></div></div>` : ""}
      <div><h3>Recent trades</h3>${table([{ h: "Symbol", f: (r) => r.symbol }, { h: "Entry", f: (r) => esc(r.entry) }, { h: "Exit", f: (r) => esc(r.exit) },
        { h: "Days", num: 1, f: (r) => r.days }, { h: "Return", num: 1, f: (r) => pct(r.return, 2), cls: (r) => cls(r.return) }], (s.trades_recent || []).slice().reverse())}</div>
    </div>`;
  $("#close").onclick = () => { SEL = null; render(); };
  const eq = s.equity || {};
  lineChart($("#d-eq"), { dates: eq.dates, series: [{ name: "Strategy", values: eq.values || [], color: c1 }, ...(eq.benchmark ? [{ name: "SPY", values: eq.benchmark, color: cb, dash: 1 }] : [])] });
  lineChart($("#d-dd"), { dates: eq.dates, series: [{ name: "Drawdown", values: eq.drawdown || [], color: c1 }], fmt: (v) => pct(v, 0), zero: 1 });
  if (mc.fan) { const cap = DATA.config.capital, f = mc.fan, sc = (a) => a.map((v) => v * cap);
    lineChart($("#d-mc"), { dates: f.p50.map((_, i) => "step " + i), series: [{ name: "Median", values: sc(f.p50), color: c1 }], band: { lo: sc(f.p5), hi: sc(f.p95) } });
  } else $("#d-mc").innerHTML = '<div class="empty">Runs after the first backtest.</div>';
  if (s.live_history?.length) lineChart($("#d-live"), { dates: s.live_history.map((h) => h.date), series: [{ name: "Sleeve equity", values: s.live_history.map((h) => h.equity), color: c1 }] });
}

const load = (u) => fetch(u, { cache: "no-store" }).then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); });
load("../state/dashboard.json").catch(() => load("dashboard.json"))
  .then((d) => { DATA = d; render(); addEventListener("resize", () => render()); })
  .catch((e) => { $("main").innerHTML = `<div class="card">Could not load state/dashboard.json (${esc(e.message)}). Run <code>python -m autotrader pipeline</code> first.</div>`; });
