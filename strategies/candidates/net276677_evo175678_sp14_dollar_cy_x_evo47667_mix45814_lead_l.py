"""Backlog idea #276677 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo175678_sp14_dollar_cycle_regime_169315 and evo47667_mix45814_lead_l_ibs_re | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.88.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 276677
    family = "blend"
    description = "Equal-risk blend of evo175678_sp14_dollar_cycle_regime_169315 and evo47667_mix45814_lead_l_ibs_re | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.88."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "HYG", "XLK", "TQQQ"]
    trade_symbols = ["SMH", "IEF", "XLK"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.1, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
