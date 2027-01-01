"""Backlog idea #431900 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix378212_ibs_reversion; ix371155_tug_of_war_regime; g_bscaled_multi_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431900
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix378212_ibs_reversion; ix371155_tug_of_war_regime; g_bscaled_multi_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "QQQ", "GLD", "SMH", "SPY", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "SHY"]
    trade_symbols = ["TQQQ", "SMH", "GLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'tug_of_war_regime', 'symbols': ['IWM', 'QQQ', 'GLD', 'SMH'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'GLD', 'n': 50, 'mode': 'divergence', 'ma': 200, 'thr': 0.0, 'trend': 80, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
