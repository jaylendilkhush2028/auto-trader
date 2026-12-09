"""Backlog idea #55276 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_lrs_qqq_150_tqqq_ief; sp1_lead_lag_22355; sp2_anchor_52w_38336.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55276
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_lrs_qqq_150_tqqq_ief; sp1_lead_lag_22355; sp2_anchor_52w_38336."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TQQQ", "IEF", "HYG", "XLK", "TLT", "SPY", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "SHY"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'anchor_52w', 'symbols': ['QQQ', 'TQQQ', 'SHY'], 'params': {'anchor': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'window': 189, 'hist': 1260, 'beta': 0.0, 'mode': 'rank', 'freq': 'D', 'lookback': 504, 'q': 0.2}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
