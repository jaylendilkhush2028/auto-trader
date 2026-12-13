"""Backlog idea #228314 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix226847_stock__breadt and mix30195_ratio__ibs_re | network link: their monthly returns correlate +0.29, estimated blend Sharpe 2.01.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 228314
    family = "blend"
    description = "Equal-risk blend of mix226847_stock__breadt and mix30195_ratio__ibs_re | network link: their monthly returns correlate +0.29, estimated blend Sharpe 2.01."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "SSO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "GLD", "SPY", "XLI", "XLU", "UPRO"]
    trade_symbols = ["QQQ", "TLT", "SSO", "SPY", "GLD", "IEF", "UPRO"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SSO'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 9, 'trend': 120}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF', 'GLD', 'SPY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 250, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['UPRO', 'SPY'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}], 'risk_parity': True}
    overlays = []
