"""Backlog idea #249904 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_69ab9478fbd9_blend and sp12_amihud_regime_146466 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.87.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 249904
    family = "blend"
    description = "Equal-risk blend of lap_69ab9478fbd9_blend and sp12_amihud_regime_146466 | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.87."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QQQ", "IEF", "IWM", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 126, 'q': 0.9, 'mode': 'rebound', 'trend': 312, 'freq': 'W', 'fast': 5}, 'overlays': ['atr_size'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
