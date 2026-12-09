"""Backlog idea #38643 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20359; sp1_lead_lag_23731; evo16827_c5_ov_kelly_ratio_xli_xlu_50_qqq | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38643
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_20359; sp1_lead_lag_23731; evo16827_c5_ov_kelly_ratio_xli_xlu_50_qqq | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "IEF", "SPY", "SSO", "XLI", "XLU"]
    trade_symbols = ["SMH", "SSO", "IEF", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.09, 'exit': 0.35, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'SSO'], 'params': {'leader': 'HYG', 'n': 51, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
