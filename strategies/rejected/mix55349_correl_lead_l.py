"""Backlog idea #55349 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp5_correlation_regime_50224; sp1_lead_lag_24511.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55349
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp5_correlation_regime_50224; sp1_lead_lag_24511."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "UPRO", "LQD", "QQQ", "SHY", "QLD"]
    trade_symbols = ["UPRO", "QLD", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 13, 'lookback': 756, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'QLD'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
