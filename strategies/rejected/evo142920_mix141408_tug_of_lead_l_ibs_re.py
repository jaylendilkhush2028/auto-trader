"""Backlog idea #142920 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133502; sp7_lead_lag_71524; sp1_ibs_reversion_18807 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142920
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133502; sp7_lead_lag_71524; sp1_ibs_reversion_18807 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "QQQ", "GLD", "LQD", "XLK", "IEF", "SHY", "SPY", "QLD", "TQQQ"]
    trade_symbols = ["QQQ", "GLD", "QLD", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['DIA', 'QQQ', 'GLD'], 'params': {'gauge': 'DIA', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 21, 'mode': 'smi', 'ma': 200, 'thr': 0.02, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'SHY', 'SPY', 'QLD'], 'params': {'leader': 'LQD', 'n': 30, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
