"""Backlog idea #253049 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30184_ibs_re_lead_l and sp12_macro_momentum_regime_147508 | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.82.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 253049
    family = "blend"
    description = "Equal-risk blend of mix30184_ibs_re_lead_l and sp12_macro_momentum_regime_147508 | network link: their monthly returns correlate +0.13, estimated blend Sharpe 1.82."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["QQQ", "HYG", "SHY", "SPY", "GLD", "XLI", "XLY", "XLU", "XLP", "IEF", "TIP", "SMH"]
    trade_symbols = ["QQQ", "SHY", "SMH", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'macro_momentum_regime', 'symbols': ['XLI', 'XLY', 'XLU', 'XLP', 'IEF', 'TIP', 'SMH', 'GLD', 'SPY'], 'params': {'gauges': ['growth', 'rates', 'inflation'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 63, 'thr': 0.0, 'mode': 'switch', 'trend': 0, 'freq': 'M'}, 'overlays': ['vol_target'], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
