"""Backlog idea #97131 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto53483_lead_lag; sp2_breadth_regime_34030; sp1_correlation_regime_29224; g_ratio_xhb_spy_50_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 97131
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto53483_lead_lag; sp2_breadth_regime_34030; sp1_correlation_regime_29224; g_ratio_xhb_spy_50_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "TLT", "TQQQ", "IEF", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "XHB", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "GLD", "TLT", "UPRO", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 10, 'lookback': 252, 'q': 0.9, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'SHY'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
