"""Backlog idea #95391 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_semivariance_regime_74594; evo13493_g_ratio_xli_xlu_50_tqqq_shy; sp2_correlation_regime_35604; sp6_amihud_regime_68573.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95391
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_semivariance_regime_74594; evo13493_g_ratio_xli_xlu_50_tqqq_shy; sp2_correlation_regime_35604; sp6_amihud_regime_68573."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "UPRO", "XLI", "XLU", "TQQQ", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "DIA", "TLT"]
    trade_symbols = ["UPRO", "TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'semivariance_regime', 'symbols': ['SPY', 'UPRO'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 504, 'q': 0.6, 'mode': 'scale', 'target': 0.1, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 13, 'lookback': 756, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'DIA', 'SHY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 126, 'q': 0.99, 'mode': 'rebound', 'trend': 0, 'freq': 'W', 'fast': 1}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
