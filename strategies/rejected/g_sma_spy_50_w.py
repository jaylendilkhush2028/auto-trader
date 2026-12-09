"""Backlog idea #2052 (sma_trend). Generated from research/backlog.jsonl.

Hold SPY while it closes above its 50-day average (weekly check)
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2052
    family = "sma_trend"
    description = "Hold SPY while it closes above its 50-day average (weekly check)"
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["SPY"]
    trade_symbols = []
    params = {'n': 50, 'freq': 'W'}
    overlays = []
