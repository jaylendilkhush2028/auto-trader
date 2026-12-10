"""Backlog idea #164438 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_bscaled_multi_200_upro_ief; sp7_lead_lag_72161; sp1_ibs_reversion_18936.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 164438
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_bscaled_multi_200_upro_ief; sp7_lead_lag_72161; sp1_ibs_reversion_18936."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "UPRO", "LQD", "SHY", "SMH", "TQQQ"]
    trade_symbols = ["UPRO", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'UPRO'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'UPRO', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'SPY', 'SMH', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
