"""Backlog idea #352220 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30184_ibs_re_lead_l and sp20_breadth_regime_237782 | network link: their monthly returns correlate +0.18, estimated blend Sharpe 1.98.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 352220
    family = "blend"
    description = "Equal-risk blend of mix30184_ibs_re_lead_l and sp20_breadth_regime_237782 | network link: their monthly returns correlate +0.18, estimated blend Sharpe 1.98."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "TLT"]
    trade_symbols = ["QQQ", "SHY", "SPY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'TLT'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
