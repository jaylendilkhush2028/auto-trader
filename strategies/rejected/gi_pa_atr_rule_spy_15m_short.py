"""Backlog idea #16496 (intraday_pa_atr_rule, 15m bars). Generated from research/backlog.jsonl.

[83, 148-149 ATR] ATR breakout (close > prior close + k ATR) and ATR volatility-stop trend system (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so indicator readings of trend or exhaustion persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16496
    rule = 'pa_atr_rule'
    symbols = ['SPY']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[83, 148-149 ATR] ATR breakout (close > prior close + k ATR) and ATR volatility-stop trend system (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True}."
    source = "Wilder (1978) volatility system; LeBeau & Lucas, 'Computer Analysis of the Futures Market' (chandelier)"
