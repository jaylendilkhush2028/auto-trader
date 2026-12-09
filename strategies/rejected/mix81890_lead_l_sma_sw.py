"""Backlog idea #81890 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_22357; sp6_sma_switch_62125.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81890
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp1_lead_lag_22357; sp6_sma_switch_62125."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "UPRO", "TQQQ", "SHY", "QLD"]
    trade_symbols = ["UPRO", "IEF", "QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'UPRO'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'QLD'], 'params': {'on': 'QQQ', 'n': 158, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
