"""Backlog idea #473472 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_69ab9478fbd9_blend and mix471826_dollar_stock_ | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.97.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 473472
    family = "blend"
    description = "Equal-risk blend of lap_69ab9478fbd9_blend and mix471826_dollar_stock_ | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.97."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QQQ", "IEF", "UUP", "SPY", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "SPY", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.08, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF', 'SMH', 'GLD'], 'params': {'eq': 'SMH', 'bond': 'GLD', 'trend': 300, 'n': 99}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
