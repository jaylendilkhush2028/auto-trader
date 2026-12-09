"""Backlog idea #43609 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_21632; sp1_markov_chain_25269.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43609
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: sp1_lead_lag_21632; sp1_markov_chain_25269."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "TQQQ", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 64, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'markov_chain', 'symbols': ['SMH'], 'params': {'thr': 0.44, 'window': 1000}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
