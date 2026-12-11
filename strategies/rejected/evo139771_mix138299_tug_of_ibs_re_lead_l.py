"""Backlog idea #139771 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp11_tug_of_war_regime_133098; sp7_ibs_reversion_70841; sp1_lead_lag_23087 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139771
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp11_tug_of_war_regime_133098; sp7_ibs_reversion_70841; sp1_lead_lag_23087 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "TLT", "XLK", "HYG", "SHY", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "XLK", "TQQQ"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['SPY', 'QQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 63, 'mode': 'smi', 'ma': 100, 'thr': 0.005, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.32, 'exit': 0.438, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
