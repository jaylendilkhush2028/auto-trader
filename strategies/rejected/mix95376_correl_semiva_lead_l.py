"""Backlog idea #95376 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: auto57618_correlation_regime; sp7_semivariance_regime_74544; sp1_lead_lag_22471.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95376
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: auto57618_correlation_regime; sp7_semivariance_regime_74544; sp1_lead_lag_22471."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "TLT", "QLD", "TQQQ", "SPY", "LQD"]
    trade_symbols = ["TQQQ", "TLT", "QQQ", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'TLT', 'QLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 252, 'q': 0.8, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'semivariance_regime', 'symbols': ['SPY', 'QQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'QQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.7, 'mode': 'switch', 'target': 0.2, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
