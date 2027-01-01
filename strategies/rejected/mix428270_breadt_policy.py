"""Backlog idea #428270 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_breadth_style_200_50_tqqq_ief; ix367579_policy_stance_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428270
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_breadth_style_200_50_tqqq_ief; ix367579_policy_stance_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "IEF", "SHY", "BIL", "QLD", "GLD"]
    trade_symbols = ["TQQQ", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QLD', 'GLD'], 'params': {'gauge': 'both', 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 63, 'signal': 'pct', 'thr': 0.4, 'lookback': 756, 'scale': False, 'trend': 100, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = []
