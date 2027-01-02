"""Backlog idea #500764 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net139798_lap_d16014f54375_blend_x_sp7_lead_lag_71333 and sp24_protective_aa_494029 | network link: their monthly returns correlate +0.03, estimated blend Sharpe 2.03.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 500764
    family = "blend"
    description = "Equal-risk blend of net139798_lap_d16014f54375_blend_x_sp7_lead_lag_71333 and sp24_protective_aa_494029 | network link: their monthly returns correlate +0.03, estimated blend Sharpe 2.03."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "HYG", "IEF", "QLD", "SMH", "XLY", "XLV", "IWM", "GLD", "SHY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "IEF", "SMH", "XLY", "XLV", "IWM", "GLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 4, 'n': 158}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
