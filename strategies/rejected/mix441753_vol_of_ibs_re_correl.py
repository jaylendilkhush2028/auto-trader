"""Backlog idea #441753 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix385326_vol_of_vol_regime; sp10_ibs_reversion_115959; ix383611_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 441753
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix385326_vol_of_vol_regime; sp10_ibs_reversion_115959; ix383611_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "SMH", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "IEF", "SSO"]
    trade_symbols = ["SMH", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'vol_of_vol_regime', 'symbols': ['SPY', 'SMH', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'SHY', 'vol_n': 21, 'vv_n': 126, 'kind': 'dlog', 'lookback': 1260, 'q': 0.6, 'mode': 'rising', 'target': 1.25, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'TLT', 'IEF', 'SHY', 'SSO', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.75, 'trend': 400, 'freq': 'W'}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = []
