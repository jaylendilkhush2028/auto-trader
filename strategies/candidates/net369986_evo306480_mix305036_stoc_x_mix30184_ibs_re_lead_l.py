"""Backlog idea #369986 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo306480_mix305036_stock__breadt and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.92.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 369986
    family = "blend"
    description = "Equal-risk blend of evo306480_mix305036_stock__breadt and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.92."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SMH", "SPY", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "GLD", "DIA", "QQQ", "HYG", "SHY"]
    trade_symbols = ["XLK", "TLT", "SMH", "DIA", "GLD", "QQQ", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SMH', 'SPY'], 'params': {'eq': 'SMH', 'bond': 'TLT', 'n': 5, 'trend': 128}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT', 'SMH']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'DIA'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['DIA'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['DIA', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
