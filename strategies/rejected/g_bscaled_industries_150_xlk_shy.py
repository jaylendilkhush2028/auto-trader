"""Backlog idea #5300 (breadth_scaled). Generated from research/backlog.jsonl.

XLK weight = share of 10 industry ETFs above their 150-day average (quarter steps), the rest in SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5300
    family = "breadth_scaled"
    description = "XLK weight = share of 10 industry ETFs above their 150-day average (quarter steps), the rest in SHY"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 150, 'target': 'XLK', 'safe': 'SHY'}
    overlays = []
