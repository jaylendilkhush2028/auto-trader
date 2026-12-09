"""Backlog idea #12869 (macd_cross). Generated from research/backlog.jsonl.

[11 MACD] Signal-line crossover (optionally only above zero), long/short. On SMH (daily), settings {'zero_filter': True}.
Why it might work: investors under-react and then herd, so trend and momentum readings of an indicator persist for a while.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 12869
    family = "macd_cross"
    description = "[11 MACD] Signal-line crossover (optionally only above zero), long/short. On SMH (daily), settings {'zero_filter': True}."
    source = "Appel, 'Technical Analysis: Power Tools for Active Investors' (2005); Chong & Ng (Applied Economics Letters 2008) https://doi.org/10.1080/13504850600993598"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'zero_filter': True}
    overlays = []
