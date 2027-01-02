"""Backlog idea #506020 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo49446_sp4_ibs_reversion_43738 and sp24_trend_and_vol_494950 | network link: their monthly returns correlate +0.15, estimated blend Sharpe 2.10.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 506020
    family = "blend"
    description = "Equal-risk blend of evo49446_sp4_ibs_reversion_43738 and sp24_trend_and_vol_494950 | network link: their monthly returns correlate +0.15, estimated blend Sharpe 2.10."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["TQQQ", "SPY", "HYG", "XLK", "IEF", "SHY", "QQQ", "GLD"]
    trade_symbols = ["TQQQ", "QQQ", "IEF", "XLK", "SPY", "SHY", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 160, 'n': 32, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 158}, 'overlays': ['atr_size', 'vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
