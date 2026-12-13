"""Backlog idea #348677 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo226689_mix225226_stock__breadt and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.97.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 348677
    family = "blend"
    description = "Equal-risk blend of evo226689_mix225226_stock__breadt and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.97."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "SPY", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "GLD", "QLD", "HYG", "SHY"]
    trade_symbols = ["QQQ", "TLT", "XLK", "IEF", "SMH", "SPY", "GLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH', 'SPY'], 'params': {'eq': 'SMH', 'bond': 'IEF', 'n': 10, 'trend': 225}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT', 'XLK', 'IEF', 'SMH']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 240, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
