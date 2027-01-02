"""Backlog idea #482302 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo480520_mix478792_sma_sw_lead_l and lap_d16014f54375_blend | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.97.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 482302
    family = "blend"
    description = "Equal-risk blend of evo480520_mix478792_sma_sw_lead_l and lap_d16014f54375_blend | network link: their monthly returns correlate +0.30, estimated blend Sharpe 1.97."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "GLD", "TQQQ", "SMH", "HYG", "XLK", "TLT", "IEF"]
    trade_symbols = ["SMH", "GLD", "TQQQ", "IEF", "XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ', 'SMH'], 'params': {'on': 'SPY', 'n': 96, 'risk_on': ['SMH'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 75, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'scale_out'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
