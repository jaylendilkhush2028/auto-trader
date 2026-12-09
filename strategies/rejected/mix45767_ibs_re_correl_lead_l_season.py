"""Backlog idea #45767 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_18580; sp1_correlation_regime_29084; evo30011_sp1_lead_lag_21817; sp3_seasonal_switch_42771.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45767
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_18580; sp1_correlation_regime_29084; evo30011_sp1_lead_lag_21817; sp3_seasonal_switch_42771."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "IEF", "HYG", "UPRO", "QLD", "QQQ", "SHY", "GLD"]
    trade_symbols = ["TQQQ", "SMH", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['time_exit', 'crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'UPRO', 'QLD', 'QQQ', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'seasonal_switch', 'symbols': ['QQQ', 'IEF', 'SHY', 'SPY', 'GLD'], 'params': {'risky': ['QQQ'], 'safe': ['GLD'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'IEF', 'GLD']}], 'risk_parity': False}
    overlays = []
