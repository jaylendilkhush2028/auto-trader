"""Backlog idea #519753 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xrt_xlp_50_qld_shy; g_lead_lqd_63_tqqq_shy; ix429360_correlation_regime; sp24_turbulence_regime_498220.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519753
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xrt_xlp_50_qld_shy; g_lead_lqd_63_tqqq_shy; ix429360_correlation_regime; sp24_turbulence_regime_498220."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "QLD", "SHY", "LQD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLI", "XLU", "XLB", "QQQ", "IEF", "SPY", "IWM", "HYG", "TLT"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QLD', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 252, 'smooth': 21, 'rank_n': 504, 'off_q': 0.75, 'on_q': 0.65, 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
