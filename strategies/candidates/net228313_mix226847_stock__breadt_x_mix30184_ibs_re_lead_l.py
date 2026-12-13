"""Backlog idea #228313 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix226847_stock__breadt and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 2.05.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 228313
    family = "blend"
    description = "Equal-risk blend of mix226847_stock__breadt and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 2.05."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "SSO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "TQQQ", "IEF", "GLD", "SPY", "HYG", "SHY"]
    trade_symbols = ["QQQ", "TLT", "SSO", "SPY", "GLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SSO'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 9, 'trend': 120}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'TQQQ', 'IEF', 'GLD', 'SPY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 250, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
