"""Backlog idea #39460 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_breadth_countries_100_50_qqq_ief; sp1_ratio_regime_23840; sp1_ibs_reversion_18748 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39460
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_breadth_countries_100_50_qqq_ief; sp1_ratio_regime_23840; sp1_ibs_reversion_18748 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "QQQ", "IEF", "XLI", "XLU", "SPY", "GLD"]
    trade_symbols = ["QQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI', 'QQQ', 'IEF'], 'params': {'members': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'n': 100, 'threshold': 0.5, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SPY', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 120, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
