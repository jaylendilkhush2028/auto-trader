"""Backlog idea #454139 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix394067_amihud_regime; ix411878_dow_theory_regime; sp10_ibs_reversion_115959.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 454139
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix394067_amihud_regime; ix411878_dow_theory_regime; sp10_ibs_reversion_115959."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TQQQ", "SHY", "XLI", "IYT"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.375, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'dow_theory_regime', 'symbols': ['XLI', 'IYT', 'TQQQ'], 'params': {'industrials': 'XLI', 'transports': 'IYT', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'mode': 'relative', 'ma': 200, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
