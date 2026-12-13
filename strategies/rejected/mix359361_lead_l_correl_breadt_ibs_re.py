"""Backlog idea #359361 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_20_qld_shy; sp17_correlation_regime_202787; g_breadth_industries_200_50_tqqq_shy; sp19_ibs_reversion_221085.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 359361
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_hyg_20_qld_shy; sp17_correlation_regime_202787; g_breadth_industries_200_50_tqqq_shy; sp19_ibs_reversion_221085."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QLD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT", "IEF", "TQQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["QLD", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
