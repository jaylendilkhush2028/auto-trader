"""Backlog idea #343496 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp19_lead_lag_222164; sp15_amihud_regime_178691; sp17_correlation_regime_202509.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 343496
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp19_lead_lag_222164; sp15_amihud_regime_178691; sp17_correlation_regime_202509."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SPY", "GLD", "UPRO", "IWM", "TQQQ", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "IEF", "TLT"]
    trade_symbols = ["UPRO", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'GLD', 'UPRO'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['UPRO'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 29, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'GLD', 'TLT', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 4, 'lookback': 126, 'q': 0.6, 'trend': 70, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
