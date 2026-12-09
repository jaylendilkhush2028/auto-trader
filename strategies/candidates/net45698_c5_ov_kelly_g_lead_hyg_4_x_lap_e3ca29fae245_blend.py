"""Backlog idea #45698 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of c5_ov_kelly_g_lead_hyg_40_xlk_ief and lap_e3ca29fae245_blend | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45698
    family = "blend"
    description = "Equal-risk blend of c5_ov_kelly_g_lead_hyg_40_xlk_ief and lap_e3ca29fae245_blend | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "IEF", "XLI", "XLU", "SPY", "TLT", "QQQ", "SMH"]
    trade_symbols = ["XLK", "IEF", "SPY", "TLT", "QQQ", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['SPY', 'TLT']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 10, 'trend': 150}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
