"""Backlog idea #428326 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix367578_ibs_reversion; ix367604_ratio_regime; ix369339_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428326
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix367578_ibs_reversion; ix367604_ratio_regime; ix369339_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XRT", "XLP", "TQQQ", "SHY", "IWM", "SMH", "GLD", "IEF"]
    trade_symbols = ["XLK", "TQQQ", "SHY", "SMH", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.84, 'max_hold': 10, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'TQQQ', 'SHY'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 30, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['atr_filter'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'IEF'], 'params': {'gauge': 'IWM', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 42, 'lookback': 121, 'q': 0.48, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 5}, 'overlays': ['crash_vol', 'kelly'], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': True}
    overlays = []
