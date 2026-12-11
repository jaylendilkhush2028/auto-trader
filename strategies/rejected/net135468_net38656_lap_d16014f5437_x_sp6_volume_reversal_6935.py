"""Backlog idea #135468 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net38656_lap_d16014f54375_blend_x_sp2_breadth_regime_32695 and sp6_volume_reversal_69350 | network link: their monthly returns correlate +0.05, estimated blend Sharpe 2.10.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135468
    family = "blend"
    description = "Equal-risk blend of net38656_lap_d16014f54375_blend_x_sp2_breadth_regime_32695 and sp6_volume_reversal_69350 | network link: their monthly returns correlate +0.05, estimated blend Sharpe 2.10."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["XLK", "TLT", "SPY", "QQQ", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "GLD", "XLY", "IWM", "SHY"]
    trade_symbols = ["XLK", "TLT", "QQQ", "XLY", "GLD", "SHY"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'SPY'], 'params': {'eq': 'XLK', 'bond': 'TLT', 'n': 10, 'trend': 200}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'XLY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['XLY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['XLY', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['IWM', 'XLK', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'SHY', 'k': 10, 'vol_n': 20, 'hi': 1.5, 'lo': 0.7, 'move': 0.0, 'mode': 'dip', 'hold': 2, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}], 'risk_parity': True}
    overlays = []
