"""Backlog idea #87075 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_62828; ix56456_correlation_regime; sp1_ibs_reversion_21172.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 87075
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_sma_switch_62828; ix56456_correlation_regime; sp1_ibs_reversion_21172."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF"]
    trade_symbols = ["XLK", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SHY', 'XLK'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 10, 'lookback': 403, 'q': 0.75, 'trend': 0, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 16, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
