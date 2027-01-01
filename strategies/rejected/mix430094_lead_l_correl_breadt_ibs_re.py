"""Backlog idea #430094 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_qld_ief; ix371156_correlation_regime; g_breadth_industries_200_50_tqqq_shy; ix372974_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430094
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_63_qld_ief; ix371156_correlation_regime; g_breadth_industries_200_50_tqqq_shy; ix372974_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "SHY"]
    trade_symbols = ["QLD", "IEF", "SPY", "TQQQ", "SHY", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 12, 'lookback': 126, 'q': 0.99, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
