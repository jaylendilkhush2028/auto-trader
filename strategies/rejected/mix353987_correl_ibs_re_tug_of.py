"""Backlog idea #353987 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp20_correlation_regime_238305; sp10_ibs_reversion_115959; sp20_tug_of_war_regime_238389.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 353987
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp20_correlation_regime_238305; sp10_ibs_reversion_115959; sp20_tug_of_war_regime_238389."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SSO", "TQQQ", "IWM", "IEF"]
    trade_symbols = ["SSO", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 12, 'lookback': 315, 'q': 0.875, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'SPY', 'IEF', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 44, 'mode': 'smi', 'ma': 100, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
