"""Backlog idea #114200 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20639; auto57600_correlation_regime; sp9_vol_of_vol_regime_106654.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 114200
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20639; auto57600_correlation_regime; sp9_vol_of_vol_regime_106654."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "TLT", "SHY", "SSO"]
    trade_symbols = ["TQQQ", "SHY", "SSO", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TQQQ', 'TLT', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 12, 'lookback': 88, 'q': 0.8, 'trend': 200, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'SSO', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'SSO', 'risk_off': 'GLD', 'vol_n': 10, 'vv_n': 21, 'kind': 'dlog', 'lookback': 504, 'q': 0.75, 'mode': 'rising', 'target': 1.0, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'GLD']}], 'risk_parity': True}
    overlays = []
