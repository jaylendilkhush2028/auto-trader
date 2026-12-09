"""Backlog idea #95426 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp4_lead_lag_44063; auto57530_amihud_regime; sp1_ibs_reversion_20557; g_sma_tqqq_150_d.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95426
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp4_lead_lag_44063; auto57530_amihud_regime; sp1_ibs_reversion_20557; g_sma_tqqq_150_d."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "TLT", "IEF", "SPY", "TQQQ", "DIA"]
    trade_symbols = ["TQQQ", "IEF", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'TLT', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY', 'TLT'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 42, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
