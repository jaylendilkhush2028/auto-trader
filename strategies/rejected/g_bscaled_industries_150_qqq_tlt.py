"""Backlog idea #5244 (breadth_scaled). Generated from research/backlog.jsonl.

QQQ weight = share of 10 industry ETFs above their 150-day average (quarter steps), the rest in TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5244
    family = "breadth_scaled"
    description = "QQQ weight = share of 10 industry ETFs above their 150-day average (quarter steps), the rest in TLT"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 150, 'target': 'QQQ', 'safe': 'TLT'}
    overlays = []
