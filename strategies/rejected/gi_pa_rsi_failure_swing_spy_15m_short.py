"""Backlog idea #16488 (intraday_pa_rsi_failure_swing, 15m bars). Generated from research/backlog.jsonl.

[123 RSI failure swing] Wilder's bottom failure swing: RSI < 30, bounce, higher RSI low above 30, break of the bounce high (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16488
    rule = 'pa_rsi_failure_swing'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[123 RSI failure swing] Wilder's bottom failure swing: RSI < 30, bounce, higher RSI low above 30, break of the bounce high (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978)"
