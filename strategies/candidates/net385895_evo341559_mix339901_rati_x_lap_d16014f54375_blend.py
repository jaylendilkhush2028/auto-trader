"""Backlog idea #385895 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo341559_mix339901_ratio__lead_l and lap_d16014f54375_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 2.09.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 385895
    family = "blend"
    description = "Equal-risk blend of evo341559_mix339901_ratio__lead_l and lap_d16014f54375_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 2.09."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLI", "XLU", "SPY", "GLD", "IEF", "UPRO", "SHY", "XLK", "QLD", "TLT", "QQQ"]
    trade_symbols = ["SPY", "GLD", "QLD", "IEF", "XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 250, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'lead_lag', 'symbols': ['XLU', 'UPRO', 'SHY', 'IEF', 'XLK', 'SPY', 'QLD'], 'params': {'leader': 'XLU', 'n': 32, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
