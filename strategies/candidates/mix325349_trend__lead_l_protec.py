"""Backlog idea #325349 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214407; g_lead_lqd_63_qld_shy; sp18_protective_aa_214236.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325349
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp18_trend_and_vol_214407; g_lead_lqd_63_qld_shy; sp18_protective_aa_214236."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "QQQ", "SMH", "LQD", "QLD", "SHY", "XLY", "XLV", "IWM", "IEF", "TLT"]
    trade_symbols = ["SPY", "XLK", "GLD", "QQQ", "SMH", "QLD", "SHY", "XLY", "XLV", "IWM", "IEF", "TLT"]
    params = {'parts': [{'family': 'trend_and_vol', 'symbols': ['SPY', 'XLK', 'GLD', 'QQQ', 'SMH'], 'params': {'on': 'SPY', 'trend': 100, 'n': 16, 'risk_on': ['SMH'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 63, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'TLT', 'GLD', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 3, 'protection': 2, 'n': 158}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
