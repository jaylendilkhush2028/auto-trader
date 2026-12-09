"""Backlog idea #55407 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix54734_hmm_regime; sp1_ibs_reversion_19886.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55407
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix54734_hmm_regime; sp1_ibs_reversion_19886."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "TQQQ"]
    trade_symbols = ["QLD", "TQQQ"]
    params = {'parts': [{'family': 'hmm_regime', 'symbols': ['QLD'], 'params': {'min_train': 400, 'iters': 12}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.64, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
