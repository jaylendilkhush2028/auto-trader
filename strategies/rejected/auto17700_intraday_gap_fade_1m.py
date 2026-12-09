"""Backlog idea #17700 (intraday_gap_fade, 1m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. DIA on 1m bars, settings {'min_gap': 0.003, 'direction': -1} | variation: min_gap 0.003 -> 0.0024; DIA -> XLF.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17700
    rule = 'gap_fade'
    symbols = ['XLF']
    timeframe = '1m'
    flat_overnight = True
    params = {'min_gap': 0.0024, 'direction': -1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. DIA on 1m bars, settings {'min_gap': 0.003, 'direction': -1} | variation: min_gap 0.003 -> 0.0024; DIA -> XLF."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
