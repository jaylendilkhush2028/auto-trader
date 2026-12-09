"""Backlog idea #39556 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix38970_correlation_regime; g_ratio_xlf_xlu_50_upro_shy; sp1_lead_lag_24169; sp1_ibs_reversion_20239.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39556
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix38970_correlation_regime; g_ratio_xlf_xlu_50_upro_shy; sp1_lead_lag_24169; sp1_ibs_reversion_20239."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SHY", "HYG", "QQQ", "SPY", "QLD", "TQQQ"]
    trade_symbols = ["UPRO", "SHY", "QLD", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 756, 'q': 0.8, 'trend': 150, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO']}, {'family': 'ratio_regime', 'symbols': ['XLF', 'XLU', 'UPRO', 'SHY'], 'params': {'num': 'XLF', 'den': 'XLU', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'QLD'], 'params': {'leader': 'HYG', 'n': 80, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'max_hold': 4}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
