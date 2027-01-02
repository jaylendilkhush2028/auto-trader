"""Backlog idea #519767 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix429360_correlation_regime; sp24_dispersion_rotation_497639; g_ratio_smh_spy_50_tqqq_shy; sp24_turbulence_regime_498272.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519767
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix429360_correlation_regime; sp24_dispersion_rotation_497639; g_ratio_smh_spy_50_tqqq_shy; sp24_turbulence_regime_498272."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TQQQ", "SPY", "SMH", "SHY", "IWM", "HYG", "LQD", "TLT"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'dispersion_rotation', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'XLK', 'risk_off': 'cash', 'disp_n': 10, 'lookback': 252, 'q': 0.7, 'mom_n': 189, 'skip': 6, 'top_k': 6, 'high_mode': 'off', 'rev_n': 504, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'SHY'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'SMH'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 504, 'smooth': 1, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'SMH', 'risk_off': 'cash', 'trend': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': True}
    overlays = []
