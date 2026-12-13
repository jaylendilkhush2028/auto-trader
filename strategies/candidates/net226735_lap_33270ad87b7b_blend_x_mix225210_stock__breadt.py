"""Backlog idea #226735 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and mix225210_stock__breadt | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.92.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 226735
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and mix225210_stock__breadt | network link: their monthly returns correlate +0.24, estimated blend Sharpe 1.92."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "TLT", "SSO", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "GLD", "QLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "SSO", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO'], 'params': {'eq': 'SSO', 'bond': 'TLT', 'n': 20, 'trend': 450}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 210, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
