"""Backlog idea #142957 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49446_sp4_ibs_reversion_43738 and sp7_ratio_regime_72060 | network link: their monthly returns correlate +0.08, estimated blend Sharpe 2.26.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142957
    family = "blend"
    description = "Equal-risk blend of evo49446_sp4_ibs_reversion_43738 and sp7_ratio_regime_72060 | network link: their monthly returns correlate +0.08, estimated blend Sharpe 2.26."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ", "XLI", "XLU", "TLT"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly', 'crash_vol', 'vol_target'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = []
