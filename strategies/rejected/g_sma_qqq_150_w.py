"""Backlog idea #2570 (sma_trend). Generated from research/backlog.jsonl.

Hold QQQ while it closes above its 150-day average (weekly check)
Why it might work: investors under-react to news, then herd, so trends persist for months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 2570
    family = "sma_trend"
    description = "Hold QQQ while it closes above its 150-day average (weekly check)"
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=962461"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'n': 150, 'freq': 'W'}
    overlays = []
