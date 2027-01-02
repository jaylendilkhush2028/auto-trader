"""Backlog idea #530238 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_xlu_63_tqqq_shy; sp25_ibs_reversion_513976; auto486348_correlation_regime; g_ratio_xrt_xlp_50_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530238
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_xlu_63_tqqq_shy; sp25_ibs_reversion_513976; auto486348_correlation_regime; g_ratio_xrt_xlp_50_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLU", "TQQQ", "SHY", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLB", "QQQ", "IEF", "GLD", "XRT"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "GLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'TQQQ', 'SHY'], 'params': {'leader': 'XLU', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QLD', 'IEF'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
