"""Backlog idea #38973 (breadth_scaled). Generated from research/backlog.jsonl.

TQQQ weight = share of US style ETFs (value/growth/size) above their 200-day average (quarter steps), the rest in IEF | slight adjustment: n 200 -> 250.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38973
    family = "breadth_scaled"
    description = "TQQQ weight = share of US style ETFs (value/growth/size) above their 200-day average (quarter steps), the rest in IEF | slight adjustment: n 200 -> 250."
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "IEF"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 250, 'target': 'TQQQ', 'safe': 'IEF'}
    overlays = []
