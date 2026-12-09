"""Backlog idea #5583 (breadth_scaled). Generated from research/backlog.jsonl.

QQQ weight = share of US style ETFs (value/growth/size) above their 100-day average (quarter steps), the rest in TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5583
    family = "breadth_scaled"
    description = "QQQ weight = share of US style ETFs (value/growth/size) above their 100-day average (quarter steps), the rest in TLT"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 100, 'target': 'QQQ', 'safe': 'TLT'}
    overlays = []
