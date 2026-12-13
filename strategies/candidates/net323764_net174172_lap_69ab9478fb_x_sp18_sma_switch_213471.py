"""Backlog idea #323764 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net174172_lap_69ab9478fbd9_blend_x_sp14_dollar_cycle_regime and sp18_sma_switch_213471 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.81.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 323764
    family = "blend"
    description = "Equal-risk blend of net174172_lap_69ab9478fbd9_blend_x_sp14_dollar_cycle_regime and sp18_sma_switch_213471 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.81."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QQQ", "IEF", "UUP", "SPY", "XLK", "GLD", "TLT"]
    trade_symbols = ["QQQ", "IEF", "SMH", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 189, 'signal': 'ret', 'thr': 0.01, 'ma': 150, 'lookback': 252, 'scale': False, 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'sma_switch', 'symbols': ['SPY', 'XLK', 'GLD', 'TLT', 'QQQ'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
