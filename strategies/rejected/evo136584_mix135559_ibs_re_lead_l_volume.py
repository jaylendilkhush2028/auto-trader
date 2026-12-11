"""Backlog idea #136584 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70171; auto57782_lead_lag; sp6_volume_reversal_69376 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 136584
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp7_ibs_reversion_70171; auto57782_lead_lag; sp6_volume_reversal_69376 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "QQQ", "IEF", "SPY", "TLT", "UPRO", "IWM", "SMH"]
    trade_symbols = ["TQQQ", "TLT", "SMH", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'UPRO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'volume_reversal', 'symbols': ['IWM', 'SMH', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'k': 10, 'vol_n': 20, 'hi': 1.5, 'lo': 0.9, 'move': 0.02, 'mode': 'filter', 'hold': 5, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
