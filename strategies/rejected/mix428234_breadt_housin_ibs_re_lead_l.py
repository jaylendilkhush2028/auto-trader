"""Backlog idea #428234 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_bscaled_multi_200_tqqq_shy; ix367669_housing_lead_regime; evo232993_sp10_ibs_reversion_115959; g_lead_hyg_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428234
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_bscaled_multi_200_tqqq_shy; ix367669_housing_lead_regime; evo232993_sp10_ibs_reversion_115959; g_lead_hyg_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "SHY", "ITB", "XLF", "HYG"]
    trade_symbols = ["TQQQ", "SHY", "XLF", "GLD", "IEF"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'housing_lead_regime', 'symbols': ['ITB', 'SPY', 'XLF', 'GLD'], 'params': {'signal': 'ITB', 'base': 'SPY', 'mode': 'high', 'n': 42, 'thr': 0.3, 'confirm': 10, 'risk_on': 'XLF', 'risk_off': 'GLD', 'trend': 0, 'freq': 'M'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLF', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.216, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
