"""Backlog idea #53216 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of lap_33270ad87b7b_blend and sp5_amihud_regime_51059 | network link: their monthly returns correlate +0.17, estimated blend Sharpe 1.80.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 53216
    family = "blend"
    description = "Equal-risk blend of lap_33270ad87b7b_blend and sp5_amihud_regime_51059 | network link: their monthly returns correlate +0.17, estimated blend Sharpe 1.80."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "IWM", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SMH", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SPY', 'risk_off': 'GLD', 'n': 5, 'lookback': 126, 'q': 0.7, 'mode': 'avoid', 'trend': 100, 'freq': 'D'}, 'overlays': ['vol_target'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
