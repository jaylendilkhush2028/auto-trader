"""Backlog idea #243556 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of g_pb_smh_5_0p08_200 and lap_d0b184431303_blend | network link: their monthly returns correlate -0.03, estimated blend Sharpe 2.08 | mutation: add overlay (half size in high-volatility markets).
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 243556
    family = "blend"
    description = "Equal-risk blend of g_pb_smh_5_0p08_200 and lap_d0b184431303_blend | network link: their monthly returns correlate -0.03, estimated blend Sharpe 2.08 | mutation: add overlay (half size in high-volatility markets)."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "XLK", "TLT", "HYG", "SPY"]
    trade_symbols = ["SMH", "XLK", "TLT", "SPY"]
    params = {'parts': [{'family': 'pullback_in_trend', 'symbols': ['SMH'], 'params': {'n': 5, 'drop': 0.08, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
