"""Backlog idea #21527 (intraday_gap_fade, 15m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. IWM on 15m bars, settings {'min_gap': 0.005, 'direction': -1} | sprint 1 (mean_reversion) variation: min_gap 0.005 -> 0.004; min_gap 0.004 -> 0.0028.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 21527
    rule = 'gap_fade'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'min_gap': 0.0028, 'direction': -1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. IWM on 15m bars, settings {'min_gap': 0.005, 'direction': -1} | sprint 1 (mean_reversion) variation: min_gap 0.005 -> 0.004; min_gap 0.004 -> 0.0028."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
