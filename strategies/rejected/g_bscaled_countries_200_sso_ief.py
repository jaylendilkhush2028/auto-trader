"""Backlog idea #8428 (breadth_scaled). Generated from research/backlog.jsonl.

SSO weight = share of 18 country ETFs above their 200-day average (quarter steps), the rest in IEF
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 8428
    family = "breadth_scaled"
    description = "SSO weight = share of 18 country ETFs above their 200-day average (quarter steps), the rest in IEF"
    source = "Keller & Keuning, 'Protective Asset Allocation' (2016): breadth-scaled exposure https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "SSO", "IEF"]
    trade_symbols = ["SSO", "IEF"]
    params = {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 200, 'target': 'SSO', 'safe': 'IEF'}
    overlays = []
