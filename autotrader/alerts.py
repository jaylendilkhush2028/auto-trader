"""Push alerts to Discord and/or Telegram.

Channels come only from environment variables (GitHub Actions secrets):
  DISCORD_WEBHOOK_URL                    -> Discord channel webhook
  TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID  -> Telegram bot message
  SMTP_USERNAME + SMTP_PASSWORD + ALERT_EMAIL_TO -> email (Gmail by default; SMTP_HOST / SMTP_PORT
                                           to use another provider; ALERT_EMAIL_TO may list several, comma-separated)
With none set, every function here is a silent no-op. Sending never raises, so an alert
problem can't break a pipeline or trading run.

`send` uses only the standard library so the "run failed" alert works even when
`pip install` was the step that failed.
"""
from __future__ import annotations

import json
import os
import urllib.request

FILE = "alerts.json"
UA = "autotrader-alerts/1.0"
DEFAULTS = {"enabled": True, "daily_loss_pct": 0.01, "drawdown_step_pct": 0.05, "sleeve_daily_loss_pct": 0.02}


def channels() -> list[str]:
    out = []
    if os.environ.get("DISCORD_WEBHOOK_URL"):
        out.append("discord")
    if os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"):
        out.append("telegram")
    if os.environ.get("SMTP_USERNAME") and os.environ.get("SMTP_PASSWORD") and os.environ.get("ALERT_EMAIL_TO"):
        out.append("email")
    return out


def _email(subject: str, body: str) -> None:
    import smtplib
    import ssl
    from email.message import EmailMessage
    user = os.environ["SMTP_USERNAME"]
    host = os.environ.get("SMTP_HOST") or "smtp.gmail.com"
    port = int(os.environ.get("SMTP_PORT") or 465)
    msg = EmailMessage()
    msg["Subject"] = subject[:200]
    msg["From"] = f"Auto Trader <{user}>"
    msg["To"] = os.environ["ALERT_EMAIL_TO"]
    msg.set_content(body)
    ctx = ssl.create_default_context()
    if port == 465:
        with smtplib.SMTP_SSL(host, port, context=ctx, timeout=20) as s:
            s.login(user, os.environ["SMTP_PASSWORD"])
            s.send_message(msg)
    else:
        with smtplib.SMTP(host, port, timeout=20) as s:
            s.starttls(context=ctx)
            s.login(user, os.environ["SMTP_PASSWORD"])
            s.send_message(msg)


def _post(url: str, payload: dict) -> None:
    req = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=15) as r:
        r.read()


def send(title: str, lines: list[str] | None = None) -> list[str]:
    """Send one message to every configured channel. Returns the channels that accepted it."""
    lines = [x for x in (lines or []) if x]
    dash = os.environ.get("DASHBOARD_URL")
    if dash:
        lines.append(f"Dashboard: {dash}")
    text = "\n".join([f"**{title}**", *lines])
    ok = []
    for ch in channels():
        try:
            if ch == "discord":
                body = text if len(text) <= 1900 else text[:1890] + "\n…"
                _post(os.environ["DISCORD_WEBHOOK_URL"], {"content": body, "username": "Auto Trader",
                                                          "allowed_mentions": {"parse": []}})
            elif ch == "email":
                _email(f"[Auto Trader] {title}", "\n".join(lines) + "\n\n(Paper trading. Sent by the auto-trader GitHub Actions.)")
            else:
                plain = text.replace("**", "")
                _post(f"https://api.telegram.org/bot{os.environ['TELEGRAM_BOT_TOKEN']}/sendMessage",
                      {"chat_id": os.environ["TELEGRAM_CHAT_ID"], "text": plain[:4000],
                       "disable_web_page_preview": True})
            ok.append(ch)
        except Exception as exc:  # never let an alert break a run
            print(f"alert via {ch} failed: {type(exc).__name__}")
    return ok


# --- event detection (these need the full package; send() above does not) --------------

def _cfg() -> dict:
    from .config import settings
    return {**DEFAULTS, **(settings().get("alerts") or {})}


def _fmt_stats(bt: dict) -> str:
    def p(v):
        return f"{v:.1%}" if isinstance(v, (int, float)) else "–"
    sh = bt.get("sharpe")
    return (f"Sharpe {sh:.2f}" if isinstance(sh, (int, float)) else "Sharpe –") + \
        f", CAGR {p(bt.get('cagr'))}, max DD {p(bt.get('max_drawdown'))}"


def after_pipeline(summary: dict) -> list[str]:
    """Alert when a strategy passes the pre-forward tests, gets approved, or finishes a forward test."""
    if not _cfg()["enabled"] or not channels():
        return []
    from . import state
    recs = state.read("pipeline.json", {"strategies": {}}).get("strategies", {})
    sent = []
    for name in summary.get("promoted", []):
        r = recs.get(name, {})
        luck = " (luck warning: deflated Sharpe below 0.95)" if r.get("luck_flag") else ""
        fw = r.get("forward", {})
        sent += send(f"✅ Strategy passed: {name}",
                     [f"Passed backtest, Monte Carlo and black-day tests{luck}.",
                      _fmt_stats(r.get("backtest", {})),
                      f"Paper forward test {fw.get('start', '?')} to {fw.get('end', '?')}: 3-day check, 3-week review, 2-month final."])
    for name in summary.get("approved", []):
        r = recs.get(name, {})
        lv = (r.get("forward") or {}).get("live", {})
        sent += send(f"🏁 Strategy approved: {name}",
                     [f"Passed its 2-month forward test (paper return {lv.get('return', 0):.2%}). "
                      "The combiner can now use it.", f"Rundown: {(r.get('forward') or {}).get('rundown', 'reports/')}"])
    pulled = summary.get("pulled_market", [])
    if pulled:
        sent += send(f"⛔ {len(pulled)} strateg{'y' if len(pulled) == 1 else 'ies'} pulled: not beating the market",
                     ["They earned less than SPY buy-and-hold over their own backtest dates (standing rule).",
                      ", ".join(pulled[:20]) + (f" and {len(pulled) - 20} more" if len(pulled) > 20 else "")])
    for name in summary.get("review_passed", []):
        r = recs.get(name, {})
        lv = (r.get("forward") or {}).get("live", {})
        sent += send(f"📈 3-week review passed: {name}",
                     [f"Paper return so far {lv.get('return', 0):.2%}. It keeps forward testing to the 2-month final.",
                      f"Rundown: {(r.get('forward') or {}).get('rundown', 'reports/')}"])
    done = {os.path.basename(str(p)) for p in summary.get("rundowns", [])}
    for name, r in recs.items():
        fw = r.get("forward") or {}
        if name in summary.get("approved", []) or os.path.basename(str(fw.get("rundown", ""))) not in done:
            continue
        sent += send(f"📄 Forward test failed: {name}",
                     [r.get("history", [{}])[-1].get("event", "")[:300], f"Rundown: {fw.get('rundown')}"])
    return sent


def after_trade(log: dict) -> list[str]:
    """Alert on a losing day, a new drawdown step, a kill switch, a losing sleeve, or order errors.
    Each alert fires once (state/alerts.json remembers what was sent)."""
    cfg = _cfg()
    if not cfg["enabled"] or not channels():
        return []
    from . import ledger, state
    memo = state.read(FILE, {"sent": {}})
    seen = memo.setdefault("sent", {})
    acct_snap = state.read("account.json")
    acct = acct_snap.get("account", {})
    day = (log.get("at") or state.now())[:10]
    sent: list[str] = []

    def once(key: str, title: str, lines: list[str]) -> None:
        if key in seen:
            return
        got = send(title, lines)
        if got:
            seen[key] = state.now()
            sent.extend(got)

    # kill switch / daily loss limit
    kill = acct_snap.get("kill") or {}
    if kill.get("killed"):
        once(f"kill:{kill.get('reason', '')}", "🛑 Trading halted",
             [kill.get("reason", ""), "Run `python -m autotrader unkill` (and push) to resume."])

    # account-level losses (only meaningful once Alpaca keys exist)
    if not acct.get("simulated") and acct.get("equity") and acct.get("last_equity"):
        eq, last = float(acct["equity"]), float(acct["last_equity"])
        chg = eq / last - 1
        if chg <= -cfg["daily_loss_pct"]:
            once(f"loss:{day}", f"🔻 Paper account down {chg:.2%} today",
                 [f"Equity ${eq:,.0f} (was ${last:,.0f} at the last close)."])
        hist = [h["equity"] for h in state.read("equity_history.json", [])] + [eq]
        peak = max(hist)
        dd = eq / peak - 1 if peak else 0.0
        step = cfg["drawdown_step_pct"]
        level = int(-dd // step) if step > 0 else 0
        if level == 0:
            memo["dd_level"] = 0
        elif level > memo.get("dd_level", 0):
            got = send(f"📉 Paper account drawdown {dd:.1%}", [f"Equity ${eq:,.0f}, peak ${peak:,.0f}."])
            if got:
                memo["dd_level"] = level
                sent.extend(got)

    # per-strategy virtual sleeves (these move even without keys)
    for name, sl in ledger.load().get("sleeves", {}).items():
        h = sl.get("history", [])
        if not h or h[-1]["date"] != day:
            continue
        prev = h[-2]["equity"] if len(h) > 1 else sl.get("start_capital")
        if prev:
            r = h[-1]["equity"] / prev - 1
            if r <= -cfg["sleeve_daily_loss_pct"]:
                once(f"sleeve:{name}:{day}", f"🔻 {name} lost {r:.2%} today",
                     [f"{sl.get('purpose', '').replace('_', ' ')} sleeve, equity ${h[-1]['equity']:,.0f}."])

    errs = [o for o in log.get("orders", []) if str(o.get("status", "")).startswith("error")]
    if errs:
        once(f"orders:{day}", f"⚠️ {len(errs)} paper order(s) failed",
             [f"{o.get('symbol')} {o.get('qty')}: {o.get('status')}"[:200] for o in errs[:5]])

    if sent:
        # keep the memo small: drop keys older than ~60 days
        cutoff = state.now()[:10]
        memo["sent"] = {k: v for k, v in seen.items() if v[:7] >= _months_ago(cutoff, 2)}
        state.write(FILE, memo)
    return sent


def _months_ago(day: str, n: int) -> str:
    y, m = int(day[:4]), int(day[5:7]) - n
    while m <= 0:
        y, m = y - 1, m + 12
    return f"{y:04d}-{m:02d}"


def safe(fn, *a) -> None:
    try:
        fn(*a)
    except Exception as exc:
        print(f"alerts skipped: {type(exc).__name__}: {exc}")
