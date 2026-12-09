"""Backlog idea #80106 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_22486; sp5_amihud_regime_51239; g_bscaled_multi_200_qld_ief; sp1_correlation_regime_27852.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80106
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_22486; sp5_amihud_regime_51239; g_bscaled_multi_200_qld_ief; sp1_correlation_regime_27852."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "SPY", "XLK", "TQQQ", "IWM", "UPRO", "GLD", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "QLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "SHY", "UPRO", "GLD", "QLD", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'XLK', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 316, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 5, 'lookback': 126, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 10, 'lookback': 504, 'q': 0.85, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO']}], 'risk_parity': False}
    overlays = []
