"""Backlog idea #95282 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and sp7_semivariance_regime_74435 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.74.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95282
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and sp7_semivariance_regime_74435 | network link: their monthly returns correlate +0.10, estimated blend Sharpe 1.74."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "IWM", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'semivariance_regime', 'symbols': ['IWM', 'SPY', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 15, 'lookback': 756, 'q': 0.7, 'mode': 'scale', 'target': 0.15, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
