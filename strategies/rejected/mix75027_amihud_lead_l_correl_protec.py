"""Backlog idea #75027 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp6_amihud_regime_68297; auto57524_lead_lag; sp1_correlation_regime_29484; sp6_protective_aa_65415.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75027
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp6_amihud_regime_68297; auto57524_lead_lag; sp1_correlation_regime_29484; sp6_protective_aa_65415."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "XLK", "HYG", "QQQ", "IEF", "SPY", "QLD", "SHY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ"]
    trade_symbols = ["SMH", "GLD", "QLD", "SHY", "TQQQ", "QQQ", "XLK", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'XLK'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 126, 'q': 0.85, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'GLD'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['GLD'], 'top_k': 3, 'protection': 2, 'n': 158}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
