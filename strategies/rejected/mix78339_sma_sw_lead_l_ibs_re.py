"""Backlog idea #78339 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: auto57568_sma_switch; sp4_lead_lag_44125; sp1_ibs_reversion_19604.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78339
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: auto57568_sma_switch; sp4_lead_lag_44125; sp1_ibs_reversion_19604."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "IEF", "SPY", "HYG", "SHY", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'IEF', 'SPY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
