"""Backlog idea #141347 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_71196; sp7_ratio_regime_71340; sp7_lead_lag_71391 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141347
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_ibs_reversion_71196; sp7_ratio_regime_71340; sp7_lead_lag_71391 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLI", "XLU", "QQQ", "IEF", "XLK", "LQD", "SHY", "SPY", "SMH"]
    trade_symbols = ["QLD", "IEF", "SMH", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.18, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'XLK', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': ['kelly', 'scale_out'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'SHY', 'SPY', 'SMH'], 'params': {'leader': 'LQD', 'n': 30, 'risk_on': ['SMH'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = ['crash_vol']
