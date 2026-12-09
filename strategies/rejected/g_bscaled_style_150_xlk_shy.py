"""Backlog idea #5726 (breadth_scaled). Generated from research/backlog.jsonl.

XLK weight = share of US style ETFs (value/growth/size) above their 150-day average (quarter steps), the rest in SHY
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5726
    family = "breadth_scaled"
    description = "XLK weight = share of US style ETFs (value/growth/size) above their 150-day average (quarter steps), the rest in SHY"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "XLK", "SHY"]
    trade_symbols = ["XLK", "SHY"]
    params = {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 150, 'target': 'XLK', 'safe': 'SHY'}
    overlays = []
