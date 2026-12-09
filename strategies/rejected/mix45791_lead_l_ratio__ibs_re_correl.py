"""Backlog idea #45791 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23019; sp1_ratio_regime_23265; sp1_ibs_reversion_18921; sp1_correlation_regime_28184.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45791
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23019; sp1_ratio_regime_23265; sp1_ibs_reversion_18921; sp1_correlation_regime_28184."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "SSO", "QQQ", "XLI", "XLU", "GLD", "QLD", "SMH", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB"]
    trade_symbols = ["QQQ", "IEF", "QLD", "GLD", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'SSO', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 10, 'lookback': 504, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
