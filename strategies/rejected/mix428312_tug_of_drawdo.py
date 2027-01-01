"""Backlog idea #428312 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: ix367680_tug_of_war_regime; g_ddc_tqqq_15_20.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428312
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: ix367680_tug_of_war_regime; g_ddc_tqqq_15_20."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "UPRO", "IEF", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['SPY', 'UPRO', 'IEF'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 10, 'mode': 'divergence', 'ma': 50, 'thr': 0.02, 'trend': 50, 'freq': 'D'}, 'overlays': ['scale_out'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'drawdown_control', 'symbols': ['TQQQ'], 'params': {'max_dd': 0.15, 'reentry': 20}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
