"""Backlog idea #398243 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo378775_evo311171_mix306665_stock__breadt and evo47667_mix45814_lead_l_ibs_re | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 398243
    family = "blend"
    description = "Equal-risk blend of evo378775_evo311171_mix306665_stock__breadt and evo47667_mix45814_lead_l_ibs_re | network link: their monthly returns correlate +0.28, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "TLT", "SPY", "SSO", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "GLD", "QLD", "DIA", "HYG", "XLK", "TQQQ"]
    trade_symbols = ["QQQ", "TLT", "DIA", "GLD", "XLK", "IEF", "SMH"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['QQQ', 'TLT', 'SPY', 'SSO'], 'params': {'eq': 'QQQ', 'bond': 'TLT', 'n': 12, 'trend': 300}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'QLD', 'DIA'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['DIA'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'atr_size'], 'trade_symbols': ['DIA', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
