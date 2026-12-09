"""Backlog idea #31723 (intraday_pa_rsi_divergence, 1h bars). Generated from research/backlog.jsonl.

[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60 (intraday bars, flat at the close) SPY on 5m bars, settings {'short': True} | common idea: market SPY -> IWM; 5m -> 1h bars.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31723
    rule = 'pa_rsi_divergence'
    symbols = ['IWM']
    timeframe = '1h'
    flat_overnight = True
    params = {'short': True}
    description = "[12 RSI divergence] Lower swing low with a higher RSI low (below 40); exit on RSI > 60 (intraday bars, flat at the close) SPY on 5m bars, settings {'short': True} | common idea: market SPY -> IWM; 5m -> 1h bars."
    source = "Wilder, 'New Concepts in Technical Trading Systems' (1978); divergence per Murphy, 'Technical Analysis of the Financial Markets'"
