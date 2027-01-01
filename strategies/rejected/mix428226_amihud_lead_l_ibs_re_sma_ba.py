"""Backlog idea #428226 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix369438_amihud_regime; ix367558_lead_lag; sp10_ibs_reversion_115959; g_band_tqqq_200_0p03.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428226
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix369438_amihud_regime; ix367558_lead_lag; sp10_ibs_reversion_115959; g_band_tqqq_200_0p03."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "IEF", "XLK", "SMH", "LQD", "QQQ", "TLT", "TQQQ"]
    trade_symbols = ["SMH", "IEF", "QQQ", "TLT", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'IEF', 'XLK', 'SMH'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 16, 'lookback': 126, 'q': 0.7, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 2}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT'], 'params': {'leader': 'LQD', 'n': 16, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
