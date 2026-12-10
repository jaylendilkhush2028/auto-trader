"""Backlog idea #112340 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57390_ibs_reversion; auto57587_lead_lag | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112340
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57390_ibs_reversion; auto57587_lead_lag | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "XLK", "SHY", "IEF", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.99, 'max_hold': 7, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'IEF', 'TQQQ', 'GLD'], 'params': {'leader': 'HYG', 'n': 10, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = ['crash_vol']
