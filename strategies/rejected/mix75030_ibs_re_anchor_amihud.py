"""Backlog idea #75030 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_19133; sp2_anchor_52w_37839; sp6_amihud_regime_67828.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 75030
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_19133; sp2_anchor_52w_37839; sp6_amihud_regime_67828."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "QLD", "GLD", "SMH", "TLT"]
    trade_symbols = ["TQQQ", "QLD", "GLD", "SMH", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.99}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'QLD', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'window': 252, 'hist': 'all', 'beta': 0.25, 'mode': 'rank', 'freq': 'W', 'lookback': 756, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': True}
    overlays = []
