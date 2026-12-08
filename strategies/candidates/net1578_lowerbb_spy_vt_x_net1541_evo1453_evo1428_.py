"""Backlog idea #1578 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lowerbb_spy_vt and net1541_evo1453_evo1428_evo865_r_x_evo842_sbcorr_qqq_tlt | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.65.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1578
    family = "blend"
    description = "Equal-risk blend of lowerbb_spy_vt and net1541_evo1453_evo1428_evo865_r_x_evo842_sbcorr_qqq_tlt | network link: their monthly returns correlate +0.09, estimated blend Sharpe 1.65."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "IWM", "IEF", "QQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["SPY", "IEF", "QQQ", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {'parts': [{'family': 'lower_band_touch', 'symbols': ['SPY'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'IEF'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 112, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': ['market_trend', 'vol_target'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT'], 'params': {'eq': 'QQQ', 'bond': 'TLT'}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'params': {}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
