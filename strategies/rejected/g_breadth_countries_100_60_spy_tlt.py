"""Backlog idea #4949 (breadth_regime). Generated from research/backlog.jsonl.

Hold SPY when more than 60% of 18 country ETFs are above their 100-day average, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4949
    family = "breadth_regime"
    description = "Hold SPY when more than 60% of 18 country ETFs are above their 100-day average, else TLT"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 100, 'threshold': 0.6, 'risk_on': ['SPY'], 'risk_off': ['TLT']}
    overlays = []
