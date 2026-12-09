"""Backlog idea #39819 (intraday_gap_fade, 30m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. TQQQ on 1h bars, settings {'min_gap': 0.005, 'direction': 1} | variation: min_gap 0.03 -> 0.045; min_gap 0.045 -> 0.09; min_gap 0.09 -> 0.135.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39819
    rule = 'gap_fade'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'min_gap': 0.135, 'direction': 1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. TQQQ on 1h bars, settings {'min_gap': 0.005, 'direction': 1} | variation: min_gap 0.03 -> 0.045; min_gap 0.045 -> 0.09; min_gap 0.09 -> 0.135."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
