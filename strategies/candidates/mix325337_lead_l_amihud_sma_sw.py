"""Backlog idea #325337 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_shy; sp12_amihud_regime_146796; sp18_sma_switch_213987.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325337
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_20_tqqq_shy; sp12_amihud_regime_146796; sp18_sma_switch_213987."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "TQQQ", "SHY", "IWM", "UPRO", "TLT", "QQQ", "GLD", "XLK", "SPY", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "TLT", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'XLK', 'SPY', 'QLD'], 'params': {'on': 'QQQ', 'n': 600, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
