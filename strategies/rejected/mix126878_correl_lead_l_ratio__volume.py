"""Backlog idea #126878 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp5_correlation_regime_50229; sp1_lead_lag_23203; g_ratio_xly_xlp_50_tqqq_ief; sp6_volume_reversal_68699.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 126878
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp5_correlation_regime_50229; sp1_lead_lag_23203; g_ratio_xly_xlp_50_tqqq_ief; sp6_volume_reversal_68699."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "TQQQ", "LQD", "QQQ", "GLD", "IEF", "IWM", "SMH"]
    trade_symbols = ["TQQQ", "SHY", "GLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 126, 'q': 0.693, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ', 'GLD'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'IEF'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'volume_reversal', 'symbols': ['IWM', 'SMH', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'k': 1, 'vol_n': 200, 'hi': 1.75, 'lo': 0.8, 'move': 0.02, 'mode': 'filter', 'hold': 21, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': False}
    overlays = []
