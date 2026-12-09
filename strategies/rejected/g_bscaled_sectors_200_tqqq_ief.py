"""Backlog idea #8396 (breadth_scaled). Generated from research/backlog.jsonl.

TQQQ weight = share of the 9 SPDR sectors above their 200-day average (quarter steps), the rest in IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8396
    family = "breadth_scaled"
    description = "TQQQ weight = share of the 9 SPDR sectors above their 200-day average (quarter steps), the rest in IEF"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}
    overlays = []
