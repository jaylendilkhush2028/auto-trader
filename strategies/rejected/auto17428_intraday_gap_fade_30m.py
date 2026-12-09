"""Backlog idea #17428 (intraday_gap_fade, 30m bars). Generated from research/backlog.jsonl.

Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. IWM on 1h bars, settings {'min_gap': 0.005, 'direction': 1} | variation: 1h -> 30m bars; IWM -> SMH.
Why it might work: opening gaps driven by thin pre-market liquidity tend to fill during the regular session.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17428
    rule = 'gap_fade'
    symbols = ['SMH']
    timeframe = '30m'
    flat_overnight = True
    params = {'min_gap': 0.01, 'direction': 1}
    description = "Opening gap: after the first bar, trade against an opening gap above the threshold until it fills or the day ends. IWM on 1h bars, settings {'min_gap': 0.005, 'direction': 1} | variation: 1h -> 30m bars; IWM -> SMH."
    source = "Caporale & Plastun, 'Price gaps: Another market anomaly?', Investment Analysts Journal 46(4), 2017 https://doi.org/10.1080/10293523.2017.1333563"
