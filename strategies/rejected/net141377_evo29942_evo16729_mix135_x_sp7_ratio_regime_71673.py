"""Backlog idea #141377 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo29942_evo16729_mix13583_lead_l_ibs_re and sp7_ratio_regime_71673 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 2.08.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141377
    family = "blend"
    description = "Equal-risk blend of evo29942_evo16729_mix13583_lead_l_ibs_re and sp7_ratio_regime_71673 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 2.08."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "XLK", "TLT", "QQQ", "XLI", "XLU", "IEF", "SPY"]
    trade_symbols = ["XLK", "TLT", "QQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly', 'market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
