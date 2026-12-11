"""Backlog idea #149329 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net38656_lap_d16014f54375_blend_x_sp2_breadth_regime_32695 and sp7_lead_lag_72562 | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.99.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 149329
    family = "blend"
    description = "Equal-risk blend of net38656_lap_d16014f54375_blend_x_sp2_breadth_regime_32695 and sp7_lead_lag_72562 | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.99."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "GLD", "XLY", "HYG", "SHY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "XLY", "GLD", "SMH", "IEF"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'XLY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['XLY', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ', 'SMH', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
