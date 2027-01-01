"""Backlog idea #430065 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix371129_lead_lag; ix371116_stock_bond_corr_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430065
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix371129_lead_lag; ix371116_stock_bond_corr_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLY", "QLD", "IEF", "SMH"]
    trade_symbols = ["QLD", "IEF", "SPY", "SMH", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLY', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 64, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'chandelier'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH', 'SHY'], 'params': {'eq': 'SMH', 'bond': 'SHY', 'trend': 300, 'n': 38}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
