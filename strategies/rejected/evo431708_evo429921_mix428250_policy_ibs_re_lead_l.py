"""Backlog idea #431708 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix367734_policy_stance_regime; sp16_ibs_reversion_187850; ix367588_lead_lag | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431708
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix367734_policy_stance_regime; sp16_ibs_reversion_187850; ix367588_lead_lag | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SHY", "BIL", "IEF", "QLD", "GLD", "TQQQ", "HYG", "QQQ", "TLT", "SPY"]
    trade_symbols = ["QLD", "GLD", "TQQQ", "QQQ", "TLT"]
    params = {'parts': [{'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QLD', 'GLD'], 'params': {'gauge': 'both', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 158, 'signal': 'ret', 'thr': 0.0, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'GLD', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly', 'scale_out'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol', 'market_trend']
