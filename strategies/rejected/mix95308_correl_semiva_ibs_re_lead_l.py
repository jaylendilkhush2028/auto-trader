"""Backlog idea #95308 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp5_correlation_regime_50389; sp7_semivariance_regime_74634; sp1_ibs_reversion_20301; auto57782_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95308
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp5_correlation_regime_50389; sp7_semivariance_regime_74634; sp1_ibs_reversion_20301; auto57782_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "UPRO", "DIA", "QLD", "HYG", "QQQ", "TLT", "TQQQ"]
    trade_symbols = ["UPRO", "GLD", "DIA", "QLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 15, 'lookback': 252, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'semivariance_regime', 'symbols': ['SPY', 'DIA'], 'params': {'gauge': 'SPY', 'risk_on': 'DIA', 'risk_off': 'cash', 'n': 10, 'lookback': 126, 'q': 0.7, 'mode': 'switch', 'target': 0.15, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['DIA']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'UPRO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
