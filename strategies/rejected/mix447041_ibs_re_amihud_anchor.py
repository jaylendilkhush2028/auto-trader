"""Backlog idea #447041 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix387101_ibs_reversion; ix394067_amihud_regime; ix397598_anchor_52w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 447041
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix387101_ibs_reversion; ix394067_amihud_regime; ix397598_anchor_52w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "SHY", "QQQ", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.375, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'anchor_52w', 'symbols': ['QQQ', 'TQQQ', 'TLT'], 'params': {'anchor': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.9, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
