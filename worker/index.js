// Auto Trader dashboard Worker.
//   /api/health  -> is the AI available?
//   /api/chat    -> answers a question about the strategies. The browser picks the relevant results out of
//                   dashboard.json / details/*.json and sends them as `context`; this only adds the
//                   instructions and calls the model (retrieval, not training).
//   /api/build   -> turns a plain-words strategy description into the builder's JSON rules.
//   everything else -> the static dashboard files.
// The model runs on Cloudflare Workers AI through the AI binding: no API key exists anywhere.

const MODEL = "@cf/meta/llama-3.3-70b-instruct-fp8-fast";
const FALLBACK_MODEL = "@cf/meta/llama-3.1-8b-instruct-fp8-fast";
const LIMITS = { question: 2000, context: 24000, history: 6, turn: 1500, text: 6000 };

const CHAT_SYSTEM = `You are the research assistant inside Jaylen's Auto Trader dashboard, an Alpaca PAPER trading bot.
It tests trading strategy ideas on liquid US ETFs: backtest (must beat SPY buy-and-hold over its own dates, Sharpe and
drawdown limits), Monte Carlo resampling, a black-day crash test, then a paper forward test (3-day check, 3-week review,
2-month final verdict). Strategies that pass everything are "approved"; the rest are "rejected".

Rules:
- Answer ONLY from the CONTEXT block. It holds the current results. If the answer isn't there, say you don't have it
  and suggest what to search for. Never invent numbers, strategies or dates.
- Use plain, friendly language. Lead with the answer. Quote the key numbers (Sharpe, CAGR, max drawdown, return vs SPY,
  which tests passed or failed and why). Percentages in the context are fractions (0.12 = 12%).
- Explain jargon briefly when you use it (Sharpe = return per unit of risk; drawdown = worst peak-to-trough drop).
- Keep it under about 220 words unless asked for more. Use short bullet lists for comparisons.
- This is paper trading. Don't tell him to put real money in or to go live; that decision is his.
- "Luck flag" means the deflated Sharpe says the result could be luck from testing so many ideas.`;

const BUILD_SYSTEM = `You convert a trading strategy described in plain words into JSON rules for a backtester.
Reply with ONE JSON object and nothing else, with these keys:
{"name": short snake_case name, "description": one sentence, "symbols": ["SPY", ...] (US tickers; default ["SPY"]),
 "timeframe": "1d" | "1h" | "30m" | "15m" | "5m" | "1m" (default "1d"),
 "entry": rule for opening a long ("" if none), "exit": rule for closing the long ("" = hold while entry is true),
 "short_entry": rule for opening a short ("" if none), "short_exit": rule for closing it ("" if none),
 "stop_loss": fraction like 0.05 or null, "take_profit": fraction or null, "max_bars": whole number or null,
 "size": fraction of the account 0.05-1 (default 1), "notes": anything you couldn't express}

Rules use a Pine Script-like language. Series: open high low close volume hl2 hlc3 ohlc4 dayofweek (1=Sunday..7)
dayofmonth month bar_index; hourly/minute bars only: hour minute time_of_day (minutes after midnight New York, 9:30=570)
session_open prev_close vwap. History: close[1] = previous bar. Operators: + - * / > < >= <= == != and or not ( ) ?:
Functions: sma(x,n) ema(x,n) rma(x,n) wma(x,n) rsi(x,n) atr(n) highest(x,n) lowest(x,n) stdev(x,n) zscore(x,n) roc(x,n)
change(x,n) mom(x,n) crossover(a,b) crossunder(a,b) cross(a,b) rising(x,n) falling(x,n) bb_upper(x,n,mult)
bb_lower(x,n,mult) bb_basis(x,n) macd(x,fast,slow) macd_signal(x,fast,slow,sig) macd_hist(x,fast,slow,sig) stoch(n)
abs(x) max(a,b) min(a,b) nz(x) log(x) sqrt(x). Lengths must be whole numbers. Nothing else exists.
A crossover entry only lasts one bar unless you give an exit rule, so give an exit for event-style entries.

Examples:
"buy SPY when RSI(2) drops below 10 above the 200 day average, sell when RSI goes over 70" ->
{"name":"rsi2_spy","description":"Buy SPY on RSI(2) < 10 in an uptrend, sell on RSI(2) > 70.","symbols":["SPY"],"timeframe":"1d",
 "entry":"rsi(close, 2) < 10 and close > sma(close, 200)","exit":"rsi(close, 2) > 70","short_entry":"","short_exit":"",
 "stop_loss":null,"take_profit":null,"max_bars":null,"size":1,"notes":""}
"QQQ hourly: buy when price breaks above the 20-bar high, exit below vwap" ->
{"name":"qqq_breakout_1h","description":"Hourly QQQ breakout above the 20-bar high, out below VWAP.","symbols":["QQQ"],
 "timeframe":"1h","entry":"close > highest(high, 20)[1]","exit":"close < vwap","short_entry":"","short_exit":"",
 "stop_loss":null,"take_profit":null,"max_bars":null,"size":1,"notes":""}`;

const json = (obj, status = 200) => new Response(JSON.stringify(obj), {
  status, headers: { "content-type": "application/json", "cache-control": "no-store", "x-robots-tag": "noindex" } });

const clip = (s, n) => String(s ?? "").slice(0, n);

function sameOrigin(request) {
  const o = request.headers.get("origin");
  if (!o) return true;   // same-origin fetches from older browsers / curl
  try { return new URL(o).host === new URL(request.url).host; } catch { return false; }
}

async function runModel(env, messages, maxTokens) {
  let lastErr;
  for (const model of [MODEL, FALLBACK_MODEL]) {
    try {
      const r = await env.AI.run(model, { messages, max_tokens: maxTokens, temperature: 0.2 });
      const text = typeof r?.response === "string" ? r.response : r?.response ? JSON.stringify(r.response)
        : r?.choices?.[0]?.message?.content || "";
      if (text.trim()) return { text: text.trim(), model };
      lastErr = new Error("empty answer");
    } catch (e) { lastErr = e; }
  }
  throw lastErr;
}

async function chat(request, env) {
  const body = await request.json().catch(() => null);
  const q = clip(body?.question, LIMITS.question).trim();
  if (!q) return json({ error: "Ask a question first." }, 400);
  const history = (Array.isArray(body?.history) ? body.history : []).slice(-LIMITS.history)
    .filter((m) => m && (m.role === "user" || m.role === "assistant"))
    .map((m) => ({ role: m.role, content: clip(m.content, LIMITS.turn) }));
  const messages = [
    { role: "system", content: CHAT_SYSTEM },
    { role: "system", content: "CONTEXT (current results from the dashboard):\n" + clip(body?.context, LIMITS.context) },
    ...history,
    { role: "user", content: q },
  ];
  const { text, model } = await runModel(env, messages, 700);
  return json({ answer: text, model });
}

async function build(request, env) {
  const body = await request.json().catch(() => null);
  const text = clip(body?.text, LIMITS.text).trim();
  if (!text) return json({ error: "Describe the strategy first." }, 400);
  const { text: out, model } = await runModel(env, [
    { role: "system", content: BUILD_SYSTEM },
    { role: "user", content: text },
  ], 600);
  const m = out.match(/\{[\s\S]*\}/);
  if (!m) return json({ error: "The AI didn't return rules. Try wording it differently or use the Parameters tab.", raw: clip(out, 500) }, 422);
  try { return json({ spec: JSON.parse(m[0]), model }); }
  catch { return json({ error: "The AI's rules couldn't be read. Try again or use the Parameters tab.", raw: clip(out, 500) }, 422); }
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname.startsWith("/api/")) {
      if (url.pathname === "/api/health") return json({ ai: !!env.AI, model: MODEL });
      if (request.method !== "POST") return json({ error: "Use POST." }, 405);
      if (!sameOrigin(request)) return json({ error: "Not allowed." }, 403);
      if (!env.AI) return json({ error: "ai_unavailable" }, 503);
      try {
        if (url.pathname === "/api/chat") return await chat(request, env);
        if (url.pathname === "/api/build") return await build(request, env);
      } catch (e) {
        const msg = String(e?.message || e);
        const quota = /neuron|quota|limit|4006|capacity/i.test(msg);
        return json({ error: quota ? "quota" : "ai_error", detail: clip(msg, 300) }, quota ? 429 : 502);
      }
      return json({ error: "Not found." }, 404);
    }
    return env.ASSETS.fetch(request);
  },
};
