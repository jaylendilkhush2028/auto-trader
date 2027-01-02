"""Backlog idea #530191 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of net352220_mix30184_ibs_re_lead_l_x_sp20_breadth_regime_2377 and sp25_ratio_regime_514872 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 2.15.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 530191
    family = "blend"
    description = "Equal-risk blend of net352220_mix30184_ibs_re_lead_l_x_sp20_breadth_regime_2377 and sp25_ratio_regime_514872 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 2.15."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "IEF", "TLT", "XLI", "XLU"]
    trade_symbols = ["QQQ", "SHY", "SPY", "GLD", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'SPY', 'IEF', 'GLD', 'TLT'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 300, 'threshold': 0.5, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
