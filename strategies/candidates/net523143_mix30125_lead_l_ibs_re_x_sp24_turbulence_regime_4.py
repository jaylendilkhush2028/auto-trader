"""Backlog idea #523143 (blend). Generated from research/backlog.jsonl.

Equal-risk blend of mix30125_lead_l_ibs_re and sp24_turbulence_regime_498272 | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.90.
Why it might work: two edges that rarely move together smooth each other's bad months.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 523143
    family = "blend"
    description = "Equal-risk blend of mix30125_lead_l_ibs_re and sp24_turbulence_regime_498272 | network link: their monthly returns correlate +0.27, estimated blend Sharpe 1.90."
    source = "Strategy network (low-correlation pairing); Markowitz (1952) diversification"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "XLK", "IWM", "LQD", "TLT", "SMH"]
    trade_symbols = ["QQQ", "IEF", "XLK", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.105, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'SMH'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 504, 'smooth': 1, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = []
