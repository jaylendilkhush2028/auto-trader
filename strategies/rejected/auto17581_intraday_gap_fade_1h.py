"""Backlog idea #17581 (intraday_gap_fade, 1h bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. SMH on 30m bars, settings {'min_gap': 0.005, 'direction': 1} | variation: min_gap 0.005 -> 0.01; min_gap 0.01 -> 0.008; 30m -> 1h bars.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17581
    rule = 'gap_fade'
    symbols = ['SMH']
    timeframe = '1h'
    flat_overnight = True
    params = {'min_gap': 0.008, 'direction': 1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. SMH on 30m bars, settings {'min_gap': 0.005, 'direction': 1} | variation: min_gap 0.005 -> 0.01; min_gap 0.01 -> 0.008; 30m -> 1h bars."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
