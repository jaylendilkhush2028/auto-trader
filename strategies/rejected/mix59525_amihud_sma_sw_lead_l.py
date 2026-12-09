"""Backlog idea #59525 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp5_amihud_regime_51239; g_lrs_qqq_150_tqqq_tlt; sp1_lead_lag_23130.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 59525
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp5_amihud_regime_51239; g_lrs_qqq_150_tqqq_tlt; sp1_lead_lag_23130."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "GLD", "QQQ", "TQQQ", "TLT", "HYG", "SHY", "SPY"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "TLT", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 5, 'lookback': 126, 'q': 0.9, 'mode': 'avoid', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'TLT'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
