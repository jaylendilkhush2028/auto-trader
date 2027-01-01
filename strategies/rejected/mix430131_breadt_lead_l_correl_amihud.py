"""Backlog idea #430131 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_bscaled_multi_200_upro_ief; ix372985_lead_lag; ix371118_correlation_regime; ix372863_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430131
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_bscaled_multi_200_upro_ief; ix372985_lead_lag; ix371118_correlation_regime; ix372863_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "LQD", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "DIA"]
    trade_symbols = ["UPRO", "IEF", "QQQ", "TLT", "GLD", "SPY"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'GLD'], 'params': {'leader': 'LQD', 'n': 151, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'SPY', 'GLD', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 10, 'lookback': 202, 'q': 0.49, 'trend': 125, 'freq': 'D'}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'SPY', 'IEF'], 'params': {'gauge': 'DIA', 'risk_on': 'SPY', 'risk_off': 'IEF', 'n': 79, 'lookback': 403, 'q': 0.875, 'mode': 'rebound', 'trend': 40, 'freq': 'W', 'fast': 3}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = []
