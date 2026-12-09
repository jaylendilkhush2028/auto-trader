"""Backlog idea #3061 (sma_trend). Generated from research/backlog.jsonl.

Hold XLK while it closes above its 250-day average (weekly check)
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3061
    family = "sma_trend"
    description = "Hold XLK while it closes above its 250-day average (weekly check)"
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["XLK"]
    trade_symbols = []
    params = {'n': 250, 'freq': 'W'}
    overlays = []
