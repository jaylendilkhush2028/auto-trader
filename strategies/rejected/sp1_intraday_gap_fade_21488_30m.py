"""Backlog idea #21488 (intraday_gap_fade, 30m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. SPY on 1h bars, settings {'min_gap': 0.005, 'direction': 1} | sprint 1 (mean_reversion) variation: 1h -> 30m bars; min_gap 0.005 -> 0.0063.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 21488
    rule = 'gap_fade'
    symbols = ['SPY']
    timeframe = '30m'
    flat_overnight = True
    params = {'min_gap': 0.0063, 'direction': 1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. SPY on 1h bars, settings {'min_gap': 0.005, 'direction': 1} | sprint 1 (mean_reversion) variation: 1h -> 30m bars; min_gap 0.005 -> 0.0063."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
