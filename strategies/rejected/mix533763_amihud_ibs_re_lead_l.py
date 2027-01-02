"""Backlog idea #533763 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp25_amihud_regime_515941; sp25_ibs_reversion_514025; sp25_lead_lag_515805.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 533763
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp25_amihud_regime_515941; sp25_ibs_reversion_514025; sp25_lead_lag_515805."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "QLD", "TQQQ", "HYG", "QQQ", "SHY", "SPY", "IEF"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'QLD'], 'params': {'gauge': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 68, 'lookback': 126, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
