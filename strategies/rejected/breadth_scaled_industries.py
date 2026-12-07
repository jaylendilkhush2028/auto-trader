"""Backlog idea #301 (breadth_scaled). Generated from research/backlog.jsonl.

SPY weight = share of industries above their 200-day (in quarter steps), the rest in IEF on .
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 301
    family = "breadth_scaled"
    description = "SPY weight = share of industries above their 200-day (in quarter steps), the rest in IEF on ."
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SPY", "IEF"]
    trade_symbols = ["SPY", "IEF"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200}
    overlays = []
