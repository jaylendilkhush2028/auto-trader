"""Backlog idea #341596 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp10_ibs_reversion_115959; sp19_lead_lag_221702; sp19_ratio_regime_221825.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 341596
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp10_ibs_reversion_115959; sp19_lead_lag_221702; sp19_ratio_regime_221825."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "QQQ", "SHY", "SPY", "IEF", "EEM", "SMH"]
    trade_symbols = ["TQQQ", "SPY", "IEF", "SMH", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['SPY'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF', 'SHY', 'SMH'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 140, 'risk_on': ['SMH'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
