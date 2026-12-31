"""Backlog idea #368213 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo297111_mix295598_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 2.02.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 368213
    family = "blend"
    description = "Equal-risk blend of evo297111_mix295598_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 2.02."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["LQD", "QQQ", "SHY", "IEF", "TLT", "XLI", "XLU", "SMH", "XLK", "SPY"]
    trade_symbols = ["QQQ", "SHY", "SMH", "TLT", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'TLT'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SMH'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SMH'], 'risk_off': ['TLT']}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
