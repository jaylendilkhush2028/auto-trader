"""Backlog idea #304902 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_188374; sp16_lead_lag_189577; sp16_policy_stance_regime_192537 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 304902
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_188374; sp16_lead_lag_189577; sp16_policy_stance_regime_192537 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "SHY", "IEF", "BIL", "QLD", "GLD", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IEF', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'QLD', 'GLD'], 'params': {'gauge': 'front', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 252, 'signal': 'pct', 'thr': 0.2, 'lookback': 504, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
