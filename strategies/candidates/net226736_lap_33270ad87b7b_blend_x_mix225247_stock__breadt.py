"""Backlog idea #226736 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and mix225247_stock__breadt | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.92.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 226736
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and mix225247_stock__breadt | network link: their monthly returns correlate +0.25, estimated blend Sharpe 1.92."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "TLT", "TQQQ", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "GLD", "QLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "TLT", "TQQQ", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'TQQQ', 'SPY'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 9, 'trend': 60}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['QQQ', 'TLT', 'TQQQ']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 240, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
