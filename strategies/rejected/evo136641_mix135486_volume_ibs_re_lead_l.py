"""Backlog idea #136641 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp6_volume_reversal_69364; sp1_ibs_reversion_20056; auto57570_lead_lag | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 136641
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp6_volume_reversal_69364; sp1_ibs_reversion_20056; auto57570_lead_lag | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "XLK", "IEF", "TQQQ", "HYG", "SPY"]
    trade_symbols = ["XLK", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'XLK', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'IEF', 'k': 1, 'vol_n': 50, 'hi': 1.2, 'lo': 1.0, 'move': 0.005, 'mode': 'filter', 'hold': 2, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = ['market_trend']
