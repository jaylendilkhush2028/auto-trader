"""Backlog idea #471713 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo469928_evo468093_evo466329_ix439385_dollar_cycl and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.99.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 471713
    family = "blend"
    description = "Equal-risk blend of evo469928_evo468093_evo466329_ix439385_dollar_cycl and lap_33270ad87b7b_blend | network link: their monthly returns correlate +0.21, estimated blend Sharpe 1.99."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "SPY", "HYG", "QQQ"]
    trade_symbols = ["SMH", "IEF", "QQQ"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 378, 'signal': 'pct', 'thr': 0.16, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol', 'vol_target'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
