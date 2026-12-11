"""Backlog idea #142879 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_lead_lag_71572; auto53521_ibs_reversion; sp1_ratio_regime_23647 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 142879
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_lead_lag_71572; auto53521_ibs_reversion; sp1_ratio_regime_23647 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "SMH", "TQQQ", "XLI", "XLU", "SHY"]
    trade_symbols = ["SMH", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'SMH'], 'params': {'leader': 'HYG', 'n': 90, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = ['market_trend']
