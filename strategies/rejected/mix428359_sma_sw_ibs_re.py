"""Backlog idea #428359 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix367598_sma_switch; ix367713_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428359
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix367598_sma_switch; ix367713_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SHY", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'IEF', 'SPY'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 13, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
