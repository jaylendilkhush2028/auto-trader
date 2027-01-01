"""Backlog idea #428223 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of ix369324_wf_model and net110593_lap_69ab9478fbd9_blend_x_sp8_correlation_regime_9 | network link: their monthly returns correlate +0.22, estimated blend Sharpe 1.94.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428223
    family = "blend"
    description = "Equal-risk blend of ix369324_wf_model and net110593_lap_69ab9478fbd9_blend_x_sp8_correlation_regime_9 | network link: their monthly returns correlate +0.22, estimated blend Sharpe 1.94."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "SPY", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "UPRO", "SHY"]
    trade_symbols = ["SMH", "QQQ", "IEF", "SPY", "SHY"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SMH', 'SPY'], 'params': {'model': 'random_forest', 'train': 500}, 'overlays': ['crash_vol', 'time_exit'], 'trade_symbols': ['SMH']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QQQ', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'SHY']}], 'risk_parity': True}
    overlays = []
