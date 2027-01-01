"""Backlog idea #428275 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_multi_200_60_tqqq_ief; ix367655_lead_lag; ix369315_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428275
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_multi_200_60_tqqq_ief; ix367655_lead_lag; ix369315_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "LQD", "SHY", "DIA", "SMH", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "SSO", "SHY"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'IEF', 'SHY', 'DIA', 'TQQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['scale_out'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'SHY', 'SSO'], 'params': {'gauge': 'IWM', 'risk_on': 'SSO', 'risk_off': 'SHY', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 250, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol'], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = []
