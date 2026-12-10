"""Backlog idea #139885 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp11_tug_of_war_regime_133268; sp6_amihud_regime_68191; sp1_ibs_reversion_18967.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 139885
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp11_tug_of_war_regime_133268; sp6_amihud_regime_68191; sp1_ibs_reversion_18967."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "UPRO", "TLT", "SPY", "SHY", "TQQQ"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['DIA', 'UPRO', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 42, 'mode': 'divergence', 'ma': 50, 'thr': 0.005, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 21, 'lookback': 126, 'q': 0.75, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
