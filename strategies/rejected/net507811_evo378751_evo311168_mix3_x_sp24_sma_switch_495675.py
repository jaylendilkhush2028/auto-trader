"""Backlog idea #507811 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo378751_evo311168_mix306683_breadt_ibs_re_stock_ and sp24_sma_switch_495675 | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.83.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507811
    family = "blend"
    description = "Equal-risk blend of evo378751_evo311168_mix306683_breadt_ibs_re_stock_ and sp24_sma_switch_495675 | network link: their monthly returns correlate +0.23, estimated blend Sharpe 1.83."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "SHY", "QLD", "XLK"]
    trade_symbols = ["QLD", "SHY", "TQQQ", "XLK", "TLT", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.75, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['time_exit'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 8, 'trend': 150}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT', 'IEF']}, {'family': 'sma_switch', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
