"""Backlog idea #115928 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20237; sp8_correlation_regime_90868; ix86560_vrp_switch; sp9_vol_of_vol_regime_106847.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 115928
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20237; sp8_correlation_regime_90868; ix86560_vrp_switch; sp9_vol_of_vol_regime_106847."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "GLD", "^VIX", "SHY", "DIA", "SMH"]
    trade_symbols = ["TQQQ", "GLD", "SHY", "SMH"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 12, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 6, 'lookback': 252, 'q': 0.9, 'trend': 240, 'freq': 'D'}, 'overlays': ['crash_vol', 'breakeven'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'vrp_switch', 'symbols': ['^VIX', 'SPY', 'TQQQ', 'SHY'], 'params': {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'vol_of_vol_regime', 'symbols': ['DIA', 'SMH', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'SMH', 'risk_off': 'SHY', 'vol_n': 21, 'vv_n': 21, 'kind': 'dlog', 'lookback': 252, 'q': 0.6, 'mode': 'scale', 'target': 1.25, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': False}
    overlays = []
