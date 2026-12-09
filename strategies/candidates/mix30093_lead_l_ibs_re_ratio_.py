"""Backlog idea #32076 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_126_qqq_ief; sp1_ibs_reversion_19730; sp1_ratio_regime_24366.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 32076
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_126_qqq_ief; sp1_ibs_reversion_19730; sp1_ratio_regime_24366."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SMH", "SPY", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 126, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 24, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 156, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}], 'risk_parity': True}
    overlays = []
