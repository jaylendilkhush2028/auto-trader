"""Backlog idea #524952 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; sp24_turbulence_regime_498356; sp25_ibs_reversion_513220; evo505977_evo493729_auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524952
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xhb_spy_200_sso_shy; sp24_turbulence_regime_498356; sp25_ibs_reversion_513220; evo505977_evo493729_auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XHB", "SPY", "SSO", "SHY", "TLT", "GLD", "QLD", "XLP", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "IEF"]
    trade_symbols = ["SSO", "SHY", "QLD", "XLP", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'QLD', 'XLP'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 126, 'smooth': 10, 'rank_n': 756, 'off_q': 0.8, 'on_q': 0.8, 'risk_on': 'QLD', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLP']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
