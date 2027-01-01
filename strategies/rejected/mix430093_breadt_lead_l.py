"""Backlog idea #430093 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_bscaled_style_200_tqqq_ief; ix371203_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430093
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_bscaled_style_200_tqqq_ief; ix371203_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "IEF", "LQD", "QQQ", "TLT", "SHY", "XLK", "SMH"]
    trade_symbols = ["TQQQ", "IEF", "SMH", "TLT"]
    params = {'parts': [{'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'SPY', 'XLK', 'SMH'], 'params': {'leader': 'LQD', 'n': 64, 'risk_on': ['SMH'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': False}
    overlays = []
