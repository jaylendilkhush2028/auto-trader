"""Backlog idea #184686 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp7_ibs_reversion_70696; sp9_amihud_regime_105338.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 184686
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp7_ibs_reversion_70696; sp9_amihud_regime_105338."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "SMH", "SHY", "UPRO"]
    trade_symbols = ["TQQQ", "UPRO", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'SHY', 'UPRO'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 4, 'lookback': 252, 'q': 0.938, 'mode': 'avoid', 'trend': 50, 'freq': 'W', 'fast': 10}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
