"""Backlog idea #428236 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: ix369473_correlation_regime; ix369315_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428236
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: ix369473_correlation_regime; ix369315_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "TLT", "IEF", "SMH", "IWM", "GLD", "SSO"]
    trade_symbols = ["SMH", "SHY", "SSO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'TLT', 'IEF', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 22, 'lookback': 1008, 'q': 0.36, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SHY', 'SSO'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': True}
    overlays = []
