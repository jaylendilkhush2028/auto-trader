"""Backlog idea #45762 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_24077; sp3_sma_switch_42359.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45762
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_24077; sp3_sma_switch_42359."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "GLD", "TQQQ", "QQQ", "IEF"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'SPY', 'IEF', 'XLK', 'SHY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': False}
    overlays = []
