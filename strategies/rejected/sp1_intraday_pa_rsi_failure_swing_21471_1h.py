"""Backlog idea #21471 (intraday_pa_rsi_failure_swing, 1h bars). Generated from research/backlog.jsonl.

[123 RSI failure swing] Wilder's bottom failure swing: RSI < 30, bounce, higher RSI low above 30, break of the bounce high (intraday bars, flat at the close) QQQ on 1h bars, settings {'short': True} | sprint 1 (mean_reversion) variation: QQQ -> XLK.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 21471
    rule = 'pa_rsi_failure_swing'
    symbols = ['XLK']
    timeframe = '1h'
    flat_overnight = True
    params = {'short': True}
    description = "[123 RSI failure swing] Wilder's bottom failure swing: RSI < 30, bounce, higher RSI low above 30, break of the bounce high (intraday bars, flat at the close) QQQ on 1h bars, settings {'short': True} | sprint 1 (mean_reversion) variation: QQQ -> XLK."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978)"
