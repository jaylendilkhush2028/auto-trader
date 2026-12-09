"""Backlog idea #30113 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ratio_regime_23879; sp1_lead_lag_24538; g_sbcorr_qqq_tlt_21_200.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30113
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ratio_regime_23879; sp1_lead_lag_24538; g_sbcorr_qqq_tlt_21_200."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "HYG", "XLK", "SPY", "TLT"]
    trade_symbols = ["QQQ", "IEF", "XLK", "TLT"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 21, 'trend': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
