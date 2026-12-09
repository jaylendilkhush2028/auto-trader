"""Backlog idea #21517 (intraday_gap_fade, 1m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. XLF on 1m bars, settings {'min_gap': 0.005, 'direction': -1} | sprint 1 (mean_reversion) variation: min_gap 0.005 -> 0.01; XLF -> TLT.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 21517
    rule = 'gap_fade'
    symbols = ['TLT']
    timeframe = '1m'
    flat_overnight = True
    params = {'min_gap': 0.01, 'direction': -1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. XLF on 1m bars, settings {'min_gap': 0.005, 'direction': -1} | sprint 1 (mean_reversion) variation: min_gap 0.005 -> 0.01; XLF -> TLT."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
