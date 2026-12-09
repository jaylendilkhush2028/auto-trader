"""Backlog idea #38670 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22004; sp1_ibs_reversion_20925; sp1_correlation_regime_28435; c5_vrp_switch_tqqq_ief_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38670
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22004; sp1_ibs_reversion_20925; sp1_correlation_regime_28435; c5_vrp_switch_tqqq_ief_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "SHY", "SPY", "IEF", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "^VIX"]
    trade_symbols = ["XLK", "IEF", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'SHY', 'SPY', 'IEF'], 'params': {'leader': 'LQD', 'n': 101, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 7, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 30, 'lookback': 756, 'q': 0.75, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'IEF'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
