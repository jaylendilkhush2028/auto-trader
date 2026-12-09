"""Backlog idea #59548 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix58802_correlation_regime; sp1_lead_lag_23260; sp1_ratio_regime_23608.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59548
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix58802_correlation_regime; sp1_lead_lag_23260; sp1_ratio_regime_23608."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "GLD", "LQD", "SPY", "UPRO", "EEM", "SHY", "SMH", "SSO", "TQQQ"]
    trade_symbols = ["QQQ", "GLD", "UPRO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 403, 'q': 0.85, 'trend': 75, 'freq': 'D'}, 'overlays': ['breakeven'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SPY', 'UPRO'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH', 'SSO', 'TQQQ'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
