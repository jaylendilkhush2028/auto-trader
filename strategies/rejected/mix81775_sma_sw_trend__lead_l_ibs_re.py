"""Backlog idea #81775 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp6_sma_switch_62190; ix81236_trend_and_vol; sp1_lead_lag_21653; sp1_ibs_reversion_19308.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 81775
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp6_sma_switch_62190; ix81236_trend_and_vol; sp1_lead_lag_21653; sp1_ibs_reversion_19308."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SHY", "SPY", "GLD", "TQQQ", "LQD"]
    trade_symbols = ["QQQ", "SHY", "SPY", "GLD", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'SHY'], 'params': {'on': 'QQQ', 'n': 225, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 151}, 'overlays': ['atr_size'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 79, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
