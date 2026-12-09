"""Backlog idea #100677 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_ratio_xli_xlu_50_tqqq_shy; sp6_amihud_regime_66483.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 100677
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_ratio_xli_xlu_50_tqqq_shy; sp6_amihud_regime_66483."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "TQQQ", "SHY", "IWM", "SPY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'TQQQ', 'SPY'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 10, 'lookback': 252, 'q': 0.75, 'mode': 'avoid', 'trend': 0, 'freq': 'W'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
