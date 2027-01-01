"""Backlog idea #430080 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_qld_shy; ix372845_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 430080
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: g_lead_lqd_20_qld_shy; ix372845_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "SHY", "IWM", "SMH", "GLD", "IEF"]
    trade_symbols = ["QLD", "SHY", "SMH", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 29, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 8}, 'overlays': ['crash_vol', 'scale_out'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = []
