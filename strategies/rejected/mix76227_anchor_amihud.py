"""Backlog idea #76227 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_anchor_52w_37974; auto57527_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76227
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_anchor_52w_37974; auto57527_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "TLT", "UPRO", "GLD", "SHY"]
    trade_symbols = ["TQQQ", "TLT", "UPRO", "SHY"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 252, 'hist': 1260, 'beta': 0.75, 'mode': 'rank', 'freq': 'D', 'lookback': 504, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 5, 'lookback': 126, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 2}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
