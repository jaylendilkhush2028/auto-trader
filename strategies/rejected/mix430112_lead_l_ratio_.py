"""Backlog idea #430112 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix371234_lead_lag; g_ratio_xly_xlp_200_upro_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430112
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix371234_lead_lag; g_ratio_xly_xlp_200_upro_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TLT", "XLY", "XLP", "UPRO"]
    trade_symbols = ["XLK", "TLT", "UPRO", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 45, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'UPRO', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
