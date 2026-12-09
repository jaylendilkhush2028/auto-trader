"""Backlog idea #95313 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_34423; sp7_semivariance_regime_74522; sp1_ratio_regime_23647; sp6_sma_switch_61836.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95313
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_34423; sp7_semivariance_regime_74522; sp1_ratio_regime_23647; sp6_sma_switch_61836."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "UPRO", "GLD", "TQQQ", "DIA", "SMH", "QQQ", "SHY", "IWM"]
    trade_symbols = ["TQQQ", "GLD", "SMH", "IEF", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'semivariance_regime', 'symbols': ['DIA', 'SMH', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 5, 'lookback': 252, 'q': 0.9, 'mode': 'good_out', 'target': 0.12, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'IWM', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
