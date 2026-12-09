"""Backlog idea #13343 (intraday_pa_rsi_divergence, 15m bars). Generated from research/backlog.jsonl.

[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60 (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13343
    rule = 'pa_rsi_divergence'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60 (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978); divergence per Murphy, 'Technical Analysis of the Financial Markets'"
