"""Backlog idea #97169 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto57741_correlation_regime; auto57620_lead_lag; sp7_semivariance_regime_74763; sp1_ibs_reversion_20639.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97169
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto57741_correlation_regime; auto57620_lead_lag; sp7_semivariance_regime_74763; sp1_ibs_reversion_20639."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "TQQQ", "LQD", "QQQ", "TLT", "GLD", "IEF", "DIA"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "XLK"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 403, 'q': 0.792, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 140, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'semivariance_regime', 'symbols': ['DIA', 'XLK', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'XLK', 'risk_off': 'SHY', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'scale', 'target': 0.2, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
