"""Backlog idea #270362 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and mix268861_stock__correl | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.86.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 270362
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and mix268861_stock__correl | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.86."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "TLT", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY"]
    trade_symbols = ["QQQ", "IEF", "SMH", "TLT", "XLK", "SPY", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'IEF', 'TLT', 'XLK'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 4, 'trend': 150}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 10, 'lookback': 151, 'q': 0.7, 'trend': 160, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'SHY']}], 'risk_parity': True}
    overlays = []
