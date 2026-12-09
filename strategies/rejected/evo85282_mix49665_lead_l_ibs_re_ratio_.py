"""Backlog idea #85282 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22938; sp1_ibs_reversion_20910; sp1_ratio_regime_22863 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85282
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_lead_lag_22938; sp1_ibs_reversion_20910; sp1_ratio_regime_22863 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "TQQQ", "SPY", "XLI", "XLU", "SHY", "UPRO", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'SHY', 'UPRO', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 25, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
