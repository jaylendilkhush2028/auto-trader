"""Backlog idea #514574 (intraday_pa_rsi_failure_swing, 1h bars). Generated from research/backlog.jsonl.

[123 RSI failure swing] Wilder's bottom failure swing: RSI < 30, bounce, higher RSI low above 30, break of the bounce high (intraday bars, flat at the close) SPY on 1h bars, settings {'short': True} | slight adjustment: market SPY -> QQQ; hi 168 -> 134.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 514574
    rule = 'pa_rsi_failure_swing'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'short': True, 'hi': 134}
    description = "[123 RSI failure swing] Wilder's bottom failure swing: RSI < 30, bounce, higher RSI low above 30, break of the bounce high (intraday bars, flat at the close) SPY on 1h bars, settings {'short': True} | slight adjustment: market SPY -> QQQ; hi 168 -> 134."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978)"
