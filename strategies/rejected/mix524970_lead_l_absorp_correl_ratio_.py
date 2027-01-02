"""Backlog idea #524970 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xrt_20_tqqq_shy; sp25_absorption_regime_517231; evo505977_evo493729_auto486348_correlation_regime; g_ratio_xhb_spy_50_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524970
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xrt_20_tqqq_shy; sp25_absorption_regime_517231; evo505977_evo493729_auto486348_correlation_regime; g_ratio_xhb_spy_50_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "TQQQ", "SHY", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "XLU", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "QQQ", "IEF", "XHB", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "XLU", "GLD", "SSO", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XRT', 'TQQQ', 'SHY'], 'params': {'leader': 'XRT', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'TQQQ', 'XLU'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 1, 'fast': 21, 'slow': 126, 'enter': 0.75, 'exit': -0.5, 'risk_on': 'TQQQ', 'risk_off': 'XLU', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'XLU']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 14, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'SSO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
