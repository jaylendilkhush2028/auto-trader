"""Backlog idea #194326 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp9_amihud_regime_106293; g_bscaled_multi_200_upro_shy; sp1_ibs_reversion_21168.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 194326
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp9_amihud_regime_106293; g_bscaled_multi_200_upro_shy; sp1_ibs_reversion_21168."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "TQQQ", "QQQ", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "SHY"]
    trade_symbols = ["TQQQ", "UPRO", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 15, 'freq': 'W', 'fast': 3}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
