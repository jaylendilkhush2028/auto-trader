"""Backlog idea #100732 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp5_amihud_regime_51134; sp1_lead_lag_22468; g_breadth_multi_200_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100732
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp5_amihud_regime_51134; sp1_lead_lag_22468; g_breadth_multi_200_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "HYG", "XLK", "IEF", "SPY", "TQQQ", "QQQ", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT"]
    trade_symbols = ["UPRO", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 21, 'lookback': 126, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}, 'overlays': [], 'trade_symbols': ['UPRO']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
