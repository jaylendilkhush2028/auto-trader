"""Backlog idea #43640 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_19959; sp3_protective_aa_41829; sp1_lead_lag_24315.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43640
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_19959; sp3_protective_aa_41829; sp1_lead_lag_24315."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UPRO", "SPY", "QQQ", "IWM", "IEF", "GLD", "HYG", "SHY", "TQQQ"]
    trade_symbols = ["UPRO", "SPY", "QQQ", "IWM", "IEF", "GLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'protective_aa', 'symbols': ['SPY', 'QQQ', 'IWM', 'IEF', 'GLD'], 'params': {'risky': ['SPY', 'QQQ', 'IWM'], 'safe': ['GLD'], 'top_k': 2, 'protection': 2, 'n': 126}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = []
