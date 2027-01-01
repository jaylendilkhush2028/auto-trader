"""Backlog idea #417639 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix342808_lead_lag and net292394_lap_d16014f54375_blend_x_sp16_ratio_regime_189139 | network link: their monthly returns correlate +0.22, estimated blend Sharpe 2.01.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 417639
    family = "blend"
    description = "Equal-risk blend of ix342808_lead_lag and net292394_lap_d16014f54375_blend_x_sp16_ratio_regime_189139 | network link: their monthly returns correlate +0.22, estimated blend Sharpe 2.01."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "GLD", "XLK", "SMH", "TLT", "IWM"]
    trade_symbols = ["SMH", "TLT", "XLK", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'XLK', 'SMH', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend', 'atr_size'], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 468, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
