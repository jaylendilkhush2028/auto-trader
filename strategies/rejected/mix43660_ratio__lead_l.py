"""Backlog idea #43660 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_24404.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43660
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: evo13437_g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_24404."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "IEF", "SPY", "HYG", "QQQ", "SHY", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "SSO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'SSO'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
