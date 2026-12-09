"""Backlog idea #57097 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix54673_ibs_reversion; sp2_anchor_52w_37974.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57097
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix54673_ibs_reversion; sp2_anchor_52w_37974."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 252, 'hist': 1260, 'beta': 0.75, 'mode': 'rank', 'freq': 'D', 'lookback': 504, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
