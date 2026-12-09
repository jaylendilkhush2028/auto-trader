"""Backlog idea #38704 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ratio_regime_24281; sp1_lead_lag_22829; sp1_ibs_reversion_20995.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38704
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ratio_regime_24281; sp1_lead_lag_22829; sp1_ibs_reversion_20995."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "SPY", "GLD", "TQQQ", "HYG", "XLK", "TLT", "IEF", "SSO", "QQQ", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "QQQ", "IEF", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 175, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'SSO', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'max_hold': 6, 'entry': 0.14}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
