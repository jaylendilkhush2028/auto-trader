"""Backlog idea #385894 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo341526_mix339839_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.22, estimated blend Sharpe 2.16.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 385894
    family = "blend"
    description = "Equal-risk blend of evo341526_mix339839_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.22, estimated blend Sharpe 2.16."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLU", "UPRO", "SHY", "IEF", "XLK", "SPY", "QLD", "IWM", "QQQ", "GLD", "TLT"]
    trade_symbols = ["QLD", "IEF", "XLK", "GLD", "TLT", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'QLD'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'XLK'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 375, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
