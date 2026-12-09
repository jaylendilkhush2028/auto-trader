"""Backlog idea #21459 (intraday_gap_fade, 5m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. QQQ on 5m bars, settings {'min_gap': 0.005, 'direction': 1} | sprint 1 (mean_reversion) variation: 5m -> 1m bars; 1m -> 5m bars; min_gap 0.005 -> 0.0075.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 21459
    rule = 'gap_fade'
    symbols = ['QQQ']
    timeframe = '5m'
    flat_overnight = True
    params = {'min_gap': 0.0075, 'direction': 1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. QQQ on 5m bars, settings {'min_gap': 0.005, 'direction': 1} | sprint 1 (mean_reversion) variation: 5m -> 1m bars; 1m -> 5m bars; min_gap 0.005 -> 0.0075."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
