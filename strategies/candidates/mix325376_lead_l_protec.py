"""Backlog idea #325376 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_dbc_63_tqqq_ief; sp18_protective_aa_214259.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325376
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_dbc_63_tqqq_ief; sp18_protective_aa_214259."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DBC", "TQQQ", "IEF", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY", "SPY"]
    trade_symbols = ["TQQQ", "IEF", "QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['DBC', 'TQQQ', 'IEF'], 'params': {'leader': 'DBC', 'n': 63, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': True}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY', 'SPY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 4, 'protection': 0, 'n': 474}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY']}], 'risk_parity': False}
    overlays = []
