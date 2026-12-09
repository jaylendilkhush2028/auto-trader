"""Backlog idea #95395 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_27566; sp1_ibs_reversion_19886; sp1_lead_lag_21997; sp7_semivariance_regime_74336.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95395
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_27566; sp1_ibs_reversion_19886; sp1_lead_lag_21997; sp7_semivariance_regime_74336."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "GLD", "HYG", "TLT", "SPY", "IEF", "SMH", "DIA"]
    trade_symbols = ["TQQQ", "GLD", "IEF", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 30, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.3, 'exit': 0.64, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'SMH', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'semivariance_regime', 'symbols': ['DIA', 'SMH'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.85, 'mode': 'switch', 'target': 0.12, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH']}], 'risk_parity': False}
    overlays = []
