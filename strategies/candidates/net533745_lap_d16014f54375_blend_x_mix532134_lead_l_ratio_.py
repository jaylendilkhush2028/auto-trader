"""Backlog idea #533745 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and mix532134_lead_l_ratio_ | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.05.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 533745
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and mix532134_lead_l_ratio_ | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.05."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "HYG", "IEF", "QLD", "IWM", "GLD", "DIA"]
    trade_symbols = ["XLK", "TLT", "QQQ", "IEF", "DIA", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK'], 'params': {'leader': 'HYG', 'n': 51, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'DIA'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 125, 'risk_on': ['DIA'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['DIA', 'GLD']}], 'risk_parity': True}
    overlays = []
