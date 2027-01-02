"""Backlog idea #475234 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo473428_evo471645_mix470021_lead_l_stock_ and ix458729_ibs_reversion | network link: their monthly returns correlate +0.08, estimated blend Sharpe 1.95.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 475234
    family = "blend"
    description = "Equal-risk blend of evo473428_evo471645_mix470021_lead_l_stock_ and ix458729_ibs_reversion | network link: their monthly returns correlate +0.08, estimated blend Sharpe 1.95."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "TLT", "SPY", "IEF", "GLD", "QQQ", "QLD"]
    trade_symbols = ["XLK", "IEF", "QQQ", "TLT", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 9, 'trend': 192}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QLD', 'SPY'], 'params': {'entry': 0.2, 'exit': 0.64, 'max_hold': 12, 'trend': 0}, 'overlays': ['crash_vol', 'time_exit'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = []
