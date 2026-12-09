"""Backlog idea #88900 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57276_lead_lag; sp6_volume_reversal_69739.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 88900
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57276_lead_lag; sp6_volume_reversal_69739."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "TLT", "SHY", "TQQQ", "QQQ", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'QLD', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'GLD', 'k': 5, 'vol_n': 100, 'hi': 1.5, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
