"""Backlog idea #76225 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp6_sma_switch_61501; sp1_lead_lag_22299.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76225
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp6_sma_switch_61501; sp1_lead_lag_22299."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "GLD", "SPY", "HYG", "IEF"]
    trade_symbols = ["QLD", "GLD", "IEF"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'GLD', 'SPY'], 'params': {'on': 'QQQ', 'n': 168, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
