"""Backlog idea #500766 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net292394_lap_d16014f54375_blend_x_sp16_ratio_regime_189139 and sp24_trend_and_vol_493771 | network link: their monthly returns correlate +0.02, estimated blend Sharpe 2.03.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500766
    family = "blend"
    description = "Equal-risk blend of net292394_lap_d16014f54375_blend_x_sp16_ratio_regime_189139 and sp24_trend_and_vol_493771 | network link: their monthly returns correlate +0.02, estimated blend Sharpe 2.03."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "IWM", "GLD", "SHY", "XLY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "GLD", "SHY", "XLY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 468, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'trend_and_vol', 'symbols': ['QQQ', 'GLD', 'SHY', 'XLY'], 'params': {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['XLY'], 'risk_off': ['SHY'], 'long_n': 202}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
