"""Backlog idea #428369 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix369339_amihud_regime; g_breadth_multi_200_50_tqqq_shy; ix367647_ibs_reversion; g_lead_hyg_20_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428369
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix369339_amihud_regime; g_breadth_multi_200_50_tqqq_shy; ix367647_ibs_reversion; g_lead_hyg_20_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "IEF", "SPY", "QQQ", "EFA", "EEM", "VNQ", "DBC", "TLT", "TQQQ", "SHY", "XLK", "HYG", "QLD"]
    trade_symbols = ["SMH", "IEF", "TQQQ", "SHY", "XLK", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 42, 'lookback': 121, 'q': 0.48, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.225, 'exit': 0.448, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': False}
    overlays = []
