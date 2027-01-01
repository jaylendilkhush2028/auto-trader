"""Backlog idea #428319 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp22_amihud_regime_363991; ix367734_policy_stance_regime; g_ratio_xly_xlp_50_tqqq_shy; sp16_ibs_reversion_187850.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428319
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp22_amihud_regime_363991; ix367734_policy_stance_regime; g_ratio_xly_xlp_50_tqqq_shy; sp16_ibs_reversion_187850."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "SHY", "BIL", "IEF", "QLD", "XLY", "XLP"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "SHY"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 42, 'lookback': 151, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QLD', 'GLD'], 'params': {'gauge': 'both', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 158, 'signal': 'ret', 'thr': 0.0, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ratio_regime', 'symbols': ['XLY', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XLY', 'den': 'XLP', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['market_trend'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
