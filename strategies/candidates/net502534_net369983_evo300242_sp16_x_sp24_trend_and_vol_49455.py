"""Backlog idea #502534 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net369983_evo300242_sp16_ibs_rever_x_evo306489_mix305016_stoc and sp24_trend_and_vol_494557 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 502534
    family = "blend"
    description = "Equal-risk blend of net369983_evo300242_sp16_ibs_rever_x_evo306489_mix305016_stoc and sp24_trend_and_vol_494557 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "XLK", "TLT", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "UPRO", "SPY", "SMH", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "XLK", "TLT", "IEF", "SPY", "GLD", "QLD", "XLY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 5, 'trend': 134}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QLD', 'XLY'], 'params': {'on': 'SPY', 'trend': 100, 'n': 32, 'risk_on': ['XLY'], 'risk_off': ['GLD'], 'long_n': 126}, 'overlays': ['atr_size'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
