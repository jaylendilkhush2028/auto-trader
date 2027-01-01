"""Backlog idea #430105 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix372936_amihud_regime; g_bscaled_multi_200_qld_shy; g_lead_lqd_63_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430105
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix372936_amihud_regime; g_bscaled_multi_200_qld_shy; g_lead_lqd_63_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "SHY", "SPY", "QQQ", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "QLD", "LQD"]
    trade_symbols = ["SMH", "SHY", "QLD", "IEF"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'SHY', 'n': 4, 'lookback': 252, 'q': 0.6, 'mode': 'avoid', 'trend': 50, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['SMH', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD', 'SHY'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'QLD', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'IEF'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
