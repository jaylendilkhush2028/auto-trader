"""Backlog idea #197167 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and sp16_policy_stance_regime_191940 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.80.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 197167
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and sp16_policy_stance_regime_191940 | network link: their monthly returns correlate +0.20, estimated blend Sharpe 1.80."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "SHY", "BIL", "XLP"]
    trade_symbols = ["QQQ", "IEF", "SMH", "XLP"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QQQ', 'XLP', 'SPY'], 'params': {'gauge': 'both', 'risk_on': 'QQQ', 'risk_off': 'XLP', 'n': 252, 'signal': 'pct', 'thr': 0.4, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'W'}, 'overlays': ['vol_target'], 'trade_symbols': ['QQQ', 'XLP']}], 'risk_parity': True}
    overlays = []
