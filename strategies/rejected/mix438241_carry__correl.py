"""Backlog idea #438241 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp23_carry_unwind_regime_432718; ix374665_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 438241
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp23_carry_unwind_regime_432718; ix374665_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["FXY", "QLD", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "IEF", "TQQQ", "TLT"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'carry_unwind_regime', 'symbols': ['FXY', 'QLD', 'GLD'], 'params': {'funding': 'FXY', 'target': 'none', 'n': 15, 'vol_n': 126, 'enter': 2.0, 'exit': 0.25, 'risk_on': 'QLD', 'risk_off': 'GLD', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'GLD', 'IEF', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 403, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
