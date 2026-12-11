"""Backlog idea #141342 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto53521_ibs_reversion; sp1_lead_lag_22471; sp11_tug_of_war_regime_133256; sp1_ratio_regime_23647 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141342
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto53521_ibs_reversion; sp1_lead_lag_22471; sp11_tug_of_war_regime_133256; sp1_ratio_regime_23647 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "LQD", "QQQ", "SHY", "SPY", "XLK", "XLI", "XLU"]
    trade_symbols = ["TQQQ", "SHY", "XLK"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 22, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'tug_of_war_regime', 'symbols': ['SPY', 'XLK', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'SHY', 'n': 5, 'mode': 'smi', 'ma': 200, 'thr': 0.01, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'SHY', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = ['market_trend']
