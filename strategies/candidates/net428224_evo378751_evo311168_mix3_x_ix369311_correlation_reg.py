"""Backlog idea #428224 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo378751_evo311168_mix306683_breadt_ibs_re_stock_ and ix369311_correlation_regime | network link: their monthly returns correlate +0.11, estimated blend Sharpe 1.91.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428224
    family = "blend"
    description = "Equal-risk blend of evo378751_evo311168_mix306683_breadt_ibs_re_stock_ and ix369311_correlation_regime | network link: their monthly returns correlate +0.11, estimated blend Sharpe 1.91."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "SHY", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "XLK", "TLT", "IEF", "DIA"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.75, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['time_exit'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 8, 'trend': 150}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IEF', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'DIA', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['DIA', 'IEF']}], 'risk_parity': True}
    overlays = []
