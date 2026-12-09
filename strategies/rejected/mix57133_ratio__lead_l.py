"""Backlog idea #57133 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: evo13438_g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_23675.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57133
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: evo13438_g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_23675."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "IEF", "SPY", "HYG", "XLK", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
