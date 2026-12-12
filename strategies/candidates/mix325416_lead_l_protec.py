"""Backlog idea #325416 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp16_lead_lag_189577; sp18_protective_aa_214197.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325416
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp16_lead_lag_189577; sp18_protective_aa_214197."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "IEF", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['IEF'], 'top_k': 5, 'protection': 1, 'n': 189}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF']}], 'risk_parity': False}
    overlays = []
