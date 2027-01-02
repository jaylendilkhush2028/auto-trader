"""Backlog idea #519786 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp24_turbulence_regime_498256; g_breadth_industries_200_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519786
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_lqd_20_tqqq_ief; sp24_turbulence_regime_498256; g_breadth_industries_200_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "TQQQ", "IEF", "SPY", "EFA", "EEM", "TLT", "GLD", "DBC", "SMH", "XLP", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "XLP"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'TQQQ', 'IEF'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'SMH', 'XLP'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'lookback': 756, 'smooth': 10, 'rank_n': 756, 'off_q': 0.75, 'on_q': 0.75, 'risk_on': 'SMH', 'risk_off': 'XLP', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLP']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
