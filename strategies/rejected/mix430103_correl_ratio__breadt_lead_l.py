"""Backlog idea #430103 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix371190_correlation_regime; ix372911_ratio_regime; g_bscaled_multi_200_tqqq_shy; ix371121_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430103
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix371190_correlation_regime; ix372911_ratio_regime; g_bscaled_multi_200_tqqq_shy; ix371121_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "UPRO", "SPY", "GLD", "SHY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "TQQQ", "LQD"]
    trade_symbols = ["SPY", "XLK", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'UPRO', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 10, 'lookback': 202, 'q': 0.99, 'trend': 105, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'GLD', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 125, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
