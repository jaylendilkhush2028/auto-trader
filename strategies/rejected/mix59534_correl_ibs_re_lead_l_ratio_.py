"""Backlog idea #59534 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_correlation_regime_34731; sp1_ibs_reversion_19845; auto57308_lead_lag; sp1_ratio_regime_22586.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59534
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_correlation_regime_34731; sp1_ibs_reversion_19845; auto57308_lead_lag; sp1_ratio_regime_22586."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TQQQ", "UPRO", "LQD", "QQQ", "SHY", "IEF", "TLT"]
    trade_symbols = ["TQQQ", "UPRO", "SPY", "IEF", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 605, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'UPRO', 'IEF', 'SPY'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'TLT', 'SHY', 'UPRO'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 52, 'risk_on': ['UPRO'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}], 'risk_parity': True}
    overlays = []
