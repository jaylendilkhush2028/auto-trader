"""Backlog idea #38656 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_d16014f54375_blend and sp2_breadth_regime_32695 | network link: their monthly returns correlate +0.17, estimated blend Sharpe 1.91.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38656
    family = "blend"
    description = "Equal-risk blend of lap_d16014f54375_blend and sp2_breadth_regime_32695 | network link: their monthly returns correlate +0.17, estimated blend Sharpe 1.91."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "GLD", "XLY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "XLY", "GLD"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'XLY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['XLY', 'GLD']}], 'risk_parity': True}
    overlays = []
