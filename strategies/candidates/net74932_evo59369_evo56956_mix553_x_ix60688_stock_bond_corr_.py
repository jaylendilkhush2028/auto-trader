"""Backlog idea #74932 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo59369_evo56956_mix55358_ibs_re_lead_l and ix60688_stock_bond_corr_regime | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.91.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74932
    family = "blend"
    description = "Equal-risk blend of evo59369_evo56956_mix55358_ibs_re_lead_l and ix60688_stock_bond_corr_regime | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.91."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "HYG", "QQQ", "SHY", "SPY", "TLT", "IEF", "XLK", "DIA"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "TLT", "DIA"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'DIA'], 'params': {'eq': 'DIA', 'bond': 'TLT', 'n': 4, 'trend': 300}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
