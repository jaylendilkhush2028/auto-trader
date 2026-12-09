"""Backlog idea #43676 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22497; sp1_correlation_regime_28105; auto13899_breadth_scaled.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43676
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_lead_lag_22497; sp1_correlation_regime_28105; auto13899_breadth_scaled."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "GLD", "SPY", "IWM", "EFA", "EEM", "VNQ", "DBC", "IEF", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "GLD", "UPRO"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 10, 'lookback': 252, 'q': 0.8, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 250, 'target': 'UPRO', 'safe': 'GLD'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}], 'risk_parity': False}
    overlays = []
