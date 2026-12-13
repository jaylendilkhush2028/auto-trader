"""Backlog idea #339804 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49446_sp4_ibs_reversion_43738 and sp19_ratio_regime_221416 | network link: their monthly returns correlate +0.22, estimated blend Sharpe 2.09.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 339804
    family = "blend"
    description = "Equal-risk blend of evo49446_sp4_ibs_reversion_43738 and sp19_ratio_regime_221416 | network link: their monthly returns correlate +0.22, estimated blend Sharpe 2.09."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ", "IWM", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'QQQ', 'GLD', 'XLK'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 375, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': True}
    overlays = []
