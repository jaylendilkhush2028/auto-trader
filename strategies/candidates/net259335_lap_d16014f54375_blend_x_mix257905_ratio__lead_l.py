"""Backlog idea #259335 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix257905_ratio__lead_l | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.92.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 259335
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix257905_ratio__lead_l | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.92."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "XLI", "XLU", "HYG", "SHY", "UPRO"]
    trade_symbols = ["XLK", "TLT", "QQQ", "UPRO", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
