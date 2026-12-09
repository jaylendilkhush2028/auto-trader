"""Backlog idea #95389 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74573; sp1_correlation_regime_28935; sp1_ibs_reversion_19133.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95389
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_semivariance_regime_74573; sp1_correlation_regime_28935; sp1_ibs_reversion_19133."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "UPRO"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['QQQ', 'TQQQ', 'SHY'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 126, 'q': 0.85, 'mode': 'good_out', 'target': 0.12, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
