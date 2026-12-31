"""Backlog idea #368214 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo295507_mix294126_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.98.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 368214
    family = "blend"
    description = "Equal-risk blend of evo295507_mix294126_lead_l_ratio_ and lap_d16014f54375_blend | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.98."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "DIA", "XLK", "SMH", "GLD", "QLD", "TLT"]
    trade_symbols = ["QQQ", "IEF", "SPY", "GLD", "XLK", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'DIA', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'breakeven'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD', 'QLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 150, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
