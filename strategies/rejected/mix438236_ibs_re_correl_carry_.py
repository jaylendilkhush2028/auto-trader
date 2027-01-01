"""Backlog idea #438236 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix374736_ibs_reversion; sp23_correlation_regime_432187; sp23_carry_unwind_regime_432680.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438236
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix374736_ibs_reversion; sp23_correlation_regime_432187; sp23_carry_unwind_regime_432680."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "QLD", "FXF"]
    trade_symbols = ["TQQQ", "QLD", "XLU"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.294, 'exit': 0.4, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 8, 'lookback': 353, 'q': 0.7, 'trend': 225, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}, {'family': 'carry_unwind_regime', 'symbols': ['FXF', 'QLD', 'XLU'], 'params': {'funding': 'FXF', 'target': 'none', 'n': 5, 'vol_n': 126, 'enter': 2.0, 'exit': 0.0, 'risk_on': 'QLD', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
