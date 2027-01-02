"""Backlog idea #523185 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp25_absorption_regime_517480; sp24_turbulence_regime_498220; evo505977_evo493729_auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523185
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp25_absorption_regime_517480; sp24_turbulence_regime_498220; evo505977_evo493729_auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "SMH", "XLP", "IWM", "HYG", "LQD", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "IEF"]
    trade_symbols = ["SMH", "XLP", "TQQQ", "SHY", "GLD"]
    params = {'parts': [{'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 126, 'top': 1, 'fast': 5, 'slow': 252, 'enter': 0.5, 'exit': -1.0, 'risk_on': 'SMH', 'risk_off': 'XLP', 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLP']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 21, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
