"""Backlog idea #152524 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_24053; sp7_volume_reversal_73438; ix86560_vrp_switch; sp1_ibs_reversion_19284.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152524
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_24053; sp7_volume_reversal_73438; ix86560_vrp_switch; sp1_ibs_reversion_19284."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "DIA", "TQQQ", "IWM", "GLD", "SPY", "^VIX"]
    trade_symbols = ["TQQQ", "SHY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'DIA', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 88, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['IWM', 'QQQ', 'GLD', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'GLD', 'k': 10, 'vol_n': 20, 'hi': 2.0, 'lo': 0.8, 'move': 0.02, 'mode': 'filter', 'hold': 3, 'trend': 75, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
