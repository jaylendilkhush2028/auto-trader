"""Backlog idea #159897 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21133; sp7_volume_reversal_73981; sp7_lead_lag_71984.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 159897
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_21133; sp7_volume_reversal_73981; sp7_lead_lag_71984."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "SPY", "SHY", "TLT", "QLD", "HYG", "XLK", "IEF"]
    trade_symbols = ["TQQQ", "QLD", "TLT", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY', 'SHY', 'TLT', 'QLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'QLD', 'risk_off': 'TLT', 'k': 5, 'vol_n': 140, 'hi': 1.3, 'lo': 0.8, 'move': 0.005, 'mode': 'filter', 'hold': 1, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
