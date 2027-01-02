"""Backlog idea #524977 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo505976_evo493729_auto486348_correlation_regime; g_breadth_industries_200_50_sso_shy; sp25_ibs_reversion_513104; sp24_turbulence_regime_498317.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524977
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo505976_evo493729_auto486348_correlation_regime; g_breadth_industries_200_50_sso_shy; sp25_ibs_reversion_513104; sp24_turbulence_regime_498317."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "GLD", "SPY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "SSO", "SHY", "IWM", "HYG", "LQD", "TLT"]
    trade_symbols = ["TQQQ", "GLD", "SSO", "SHY", "QQQ", "XLU"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SSO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['SSO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'exit': 0.99, 'max_hold': 10, 'entry': 0.3}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 504, 'smooth': 1, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.75, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}], 'risk_parity': False}
    overlays = []
