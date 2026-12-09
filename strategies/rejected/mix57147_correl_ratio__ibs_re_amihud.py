"""Backlog idea #57147 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_27756; sp1_ratio_regime_23488; sp1_ibs_reversion_19829; sp5_amihud_regime_51259.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57147
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_27756; sp1_ratio_regime_23488; sp1_ibs_reversion_19829; sp5_amihud_regime_51259."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "SPY", "GLD", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "GLD", "SPY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 63, 'lookback': 252, 'q': 0.75, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
