"""Backlog idea #59504 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_vixts_tqqq_gld_5_1p0; ix54673_ibs_reversion; sp1_correlation_regime_28970; auto57362_ratio_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59504
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_vixts_tqqq_gld_5_1p0; ix54673_ibs_reversion; sp1_correlation_regime_28970; auto57362_ratio_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["^VIX", "^VIX3M", "TQQQ", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SMH", "SPY", "SHY"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'vix_term_structure', 'symbols': ['^VIX', '^VIX3M', 'TQQQ', 'GLD'], 'params': {'n': 5, 'threshold': 1.0, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY', 'QLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
