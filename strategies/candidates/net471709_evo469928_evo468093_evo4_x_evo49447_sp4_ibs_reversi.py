"""Backlog idea #471709 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo469928_evo468093_evo466329_ix439385_dollar_cycl and evo49447_sp4_ibs_reversion_43738 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.30.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 471709
    family = "blend"
    description = "Equal-risk blend of evo469928_evo468093_evo466329_ix439385_dollar_cycl and evo49447_sp4_ibs_reversion_43738 | network link: their monthly returns correlate +0.28, estimated blend Sharpe 2.30."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "SPY", "TQQQ", "HYG", "XLK", "SHY", "QQQ"]
    trade_symbols = ["SMH", "IEF", "TQQQ", "QQQ", "XLK"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 378, 'signal': 'pct', 'thr': 0.16, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'vol_target'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.125, 'exit': 0.96, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SHY', 'QQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
