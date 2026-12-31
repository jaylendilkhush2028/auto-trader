"""Backlog idea #394726 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of evo366504_mix362989_dollar_trend_ and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.98.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 394726
    family = "blend"
    description = "Equal-risk blend of evo366504_mix362989_dollar_trend_ and mix30184_ibs_re_lead_l | network link: their monthly returns correlate +0.26, estimated blend Sharpe 1.98."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["UUP", "SMH", "IEF", "SPY", "QQQ", "GLD", "HYG", "SHY"]
    trade_symbols = ["SMH", "IEF", "SPY", "QQQ", "GLD", "SHY"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.15, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 31, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'long_n': 176}, 'overlays': ['atr_size', 'market_trend'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
