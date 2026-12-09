"""Backlog idea #59485 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp5_amihud_regime_51178; sp1_wf_model_26051.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59485
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp5_amihud_regime_51178; sp1_wf_model_26051."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "SMH"]
    trade_symbols = ["UPRO", "TLT", "SMH"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'ensemble', 'refit': 378, 'thr': 0.385}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
