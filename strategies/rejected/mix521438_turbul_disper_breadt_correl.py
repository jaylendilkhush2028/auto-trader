"""Backlog idea #521438 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp24_turbulence_regime_498379; sp24_dispersion_rotation_497727; g_breadth_industries_200_50_upro_shy; auto486348_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521438
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp24_turbulence_regime_498379; sp24_dispersion_rotation_497727; g_breadth_industries_200_50_upro_shy; auto486348_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "UPRO", "SHY", "QQQ", "IEF", "TQQQ"]
    trade_symbols = ["SMH", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 504, 'smooth': 5, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.5, 'risk_on': 'SMH', 'risk_off': 'GLD', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'SPY', 'TLT', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'TLT', 'disp_n': 63, 'lookback': 504, 'q': 0.8, 'mom_n': 63, 'skip': 5, 'top_k': 4, 'high_mode': 'index', 'rev_n': 378, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'UPRO', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
