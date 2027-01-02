"""Backlog idea #506022 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo29962_evo16733_mix13645_ibs_re_ratio_ and sp24_turbulence_regime_498047 | network link: their monthly returns correlate +0.18, estimated blend Sharpe 1.93.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 506022
    family = "blend"
    description = "Equal-risk blend of evo29962_evo16733_mix13645_ibs_re_ratio_ and sp24_turbulence_regime_498047 | network link: their monthly returns correlate +0.18, estimated blend Sharpe 1.93."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["SMH", "XLI", "XLU", "XLK", "IEF", "SPY", "IWM", "HYG", "LQD", "TLT", "QQQ", "XLP"]
    trade_symbols = ["SMH", "XLK", "IEF", "QQQ", "XLP"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 3, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['XLK'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'QQQ', 'XLP'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 126, 'smooth': 1, 'rank_n': 504, 'off_q': 0.7, 'on_q': 0.6, 'risk_on': 'QQQ', 'risk_off': 'XLP', 'trend': 0, 'freq': 'M'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'XLP']}], 'risk_parity': True}
    overlays = []
