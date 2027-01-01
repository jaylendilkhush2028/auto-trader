"""Backlog idea #436432 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_bscaled_multi_200_tqqq_shy; sp23_carry_unwind_regime_432680.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 436432
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_bscaled_multi_200_tqqq_shy; sp23_carry_unwind_regime_432680."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "TQQQ", "SHY", "FXF", "QLD", "XLU"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "XLU"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'carry_unwind_regime', 'symbols': ['FXF', 'QLD', 'XLU'], 'params': {'funding': 'FXF', 'target': 'none', 'n': 5, 'vol_n': 126, 'enter': 2.0, 'exit': 0.0, 'risk_on': 'QLD', 'risk_off': 'XLU', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLU']}], 'risk_parity': True}
    overlays = []
