"""Backlog idea #39490 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo38616_evo29993_sp1_ibs_reversion_19172 and mix30113_ratio__lead_l_stock_ | network link: their monthly returns correlate +0.18, estimated blend Sharpe 2.16.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39490
    family = "blend"
    description = "Equal-risk blend of evo38616_evo29993_sp1_ibs_reversion_19172 and mix30113_ratio__lead_l_stock_ | network link: their monthly returns correlate +0.18, estimated blend Sharpe 2.16."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "SPY", "XLI", "XLU", "QQQ", "IEF", "HYG", "TLT"]
    trade_symbols = ["XLK", "QQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK', 'SPY'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target', 'crash_vol'], 'trade_symbols': ['XLK']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 21, 'trend': 200}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
