"""Backlog idea #76218 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 2 market-beating ideas: auto57291_amihud_regime; sp1_ibs_reversion_20290.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76218
    family = "blend"
    description = "Random equal-weight blend of 2 market-beating ideas: auto57291_amihud_regime; sp1_ibs_reversion_20290."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "SHY", "SPY", "QLD"]
    trade_symbols = ["TQQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SHY', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 17, 'lookback': 126, 'q': 0.95, 'mode': 'avoid', 'trend': 0, 'freq': 'W', 'fast': 6}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15}, 'overlays': ['crash_vol'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
