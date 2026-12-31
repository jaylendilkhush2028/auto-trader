"""Backlog idea #398245 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo378805_evo311172_mix306665_stock__breadt and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.84.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 398245
    family = "blend"
    description = "Equal-risk blend of evo378805_evo311172_mix306665_stock__breadt and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.29, estimated blend Sharpe 1.84."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "GLD", "QLD", "DIA", "HYG"]
    trade_symbols = ["QQQ", "TLT", "DIA", "GLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 12, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD', 'DIA'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['DIA'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'atr_size'], 'trade_symbols': ['DIA', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
