"""Backlog idea #29919 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0; g_bscaled_multi_100_qqq_ief; evo9900_evo9757_g_lead_hyg_40_qqq_tlt.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29919
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0; g_bscaled_multi_100_qqq_ief; evo9900_evo9757_g_lead_hyg_40_qqq_tlt."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "HYG"]
    trade_symbols = ["SMH", "QQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.075, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'target': 'QQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
