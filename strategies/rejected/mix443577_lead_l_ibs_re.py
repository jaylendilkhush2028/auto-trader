"""Backlog idea #443577 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix387045_lead_lag; ix390564_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 443577
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix387045_lead_lag; ix390564_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SHY", "QQQ", "TQQQ"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly', 'crash_vol', 'breakeven'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.56}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
