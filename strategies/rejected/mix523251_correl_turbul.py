"""Backlog idea #523251 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: evo505977_evo493729_auto486348_correlation_regime; sp24_turbulence_regime_498277.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523251
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: evo505977_evo493729_auto486348_correlation_regime; sp24_turbulence_regime_498277."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY", "IWM", "EFA", "EEM", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "SMH", "XLU"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 504, 'smooth': 42, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'SMH', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLU']}], 'risk_parity': True}
    overlays = []
