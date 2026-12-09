"""Backlog idea #5061 (breadth_regime). Generated from research/backlog.jsonl.

Hold QQQ when more than 70% of 18 country ETFs are above their 100-day average, else TLT
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 5061
    family = "breadth_regime"
    description = "Hold QQQ when more than 70% of 18 country ETFs are above their 100-day average, else TLT"
    source = "Zweig, 'Winning on Wall Street' (1986); Keller & Keuning breadth momentum (2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QQQ", "TLT"]
    trade_symbols = ["QQQ", "TLT"]
    params = {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 100, 'threshold': 0.7, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}
    overlays = []
