"""Backlog idea #428346 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_187850; ix367566_trend_and_vol; ix369325_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428346
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_187850; ix367566_trend_and_vol; ix369325_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "XLK", "GLD", "QLD", "HYG", "QQQ", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "SPY", "XLK", "GLD", "QLD", "QQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QLD'], 'params': {'on': 'SPY', 'trend': 400, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'atr_filter'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TLT'], 'params': {'leader': 'HYG', 'n': 67, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
