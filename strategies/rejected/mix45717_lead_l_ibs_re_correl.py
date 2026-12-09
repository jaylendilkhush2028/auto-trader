"""Backlog idea #45717 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24108; sp1_ibs_reversion_21013; sp1_correlation_regime_27688.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45717
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_24108; sp1_ibs_reversion_21013; sp1_correlation_regime_27688."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "DIA", "UPRO", "SMH", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "TLT"]
    trade_symbols = ["UPRO", "IEF", "SMH", "QLD", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'DIA', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.105, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'TLT', 'n': 10, 'lookback': 252, 'q': 0.75, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': True}
    overlays = []
