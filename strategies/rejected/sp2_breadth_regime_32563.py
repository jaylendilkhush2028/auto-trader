"""Backlog idea #32563 (breadth_regime). Generated from research/backlog.jsonl.

breadth_regime | sprint 2 (volatility_regime) variation: QQQ -> QLD.
Why it might work: a nearby setting of a volatility regime rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32563
    family = "breadth_regime"
    description = "breadth_regime | sprint 2 (volatility_regime) variation: QQQ -> QLD."
    source = "Sprint 2 variation of tested idea lap_50e979df678c_breadth_regime (rule: breadth_regime)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QQQ", "IEF", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 125, 'threshold': 0.4, 'risk_on': ['QLD'], 'risk_off': ['IEF']}
    overlays = ['kelly']
