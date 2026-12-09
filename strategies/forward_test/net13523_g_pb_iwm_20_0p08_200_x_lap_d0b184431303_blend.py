"""Backlog idea #13523 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_pb_iwm_20_0p08_200 and lap_d0b184431303_blend | network link: their monthly returns correlate -0.16, estimated blend Sharpe 2.11.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 13523
    family = "blend"
    description = "Equal-risk blend of g_pb_iwm_20_0p08_200 and lap_d0b184431303_blend | network link: their monthly returns correlate -0.16, estimated blend Sharpe 2.11."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["IWM", "XLK", "TLT", "HYG", "SPY"]
    trade_symbols = ["IWM", "XLK", "TLT", "SPY"]
    params = {'parts': [{'family': 'pullback_in_trend', 'symbols': ['IWM'], 'params': {'n': 20, 'drop': 0.08, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
