"""Backlog idea #1580 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ibs_rsi_qqq_vt and net1541_evo1453_evo1428_evo865_r_x_evo842_sbcorr_qqq_tlt | network link: their monthly returns correlate +0.19, estimated blend Sharpe 1.63.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1580
    family = "blend"
    description = "Equal-risk blend of ibs_rsi_qqq_vt and net1541_evo1453_evo1428_evo865_r_x_evo842_sbcorr_qqq_tlt | network link: their monthly returns correlate +0.19, estimated blend Sharpe 1.63."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "IWM", "SPY", "IEF", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "SPY", "IEF", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'ibs_rsi_combo', 'symbols': ['QQQ'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'IEF'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 112, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['market_trend', 'vol_target'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
