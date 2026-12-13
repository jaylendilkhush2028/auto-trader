"""Backlog idea #362952 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: evo276628_evo175679_sp14_dollar_cycle_regime_16931; sp19_ibs_reversion_221085; g_ratio_smh_spy_200_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 362952
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: evo276628_evo175679_sp14_dollar_cycle_regime_16931; sp19_ibs_reversion_221085; g_ratio_smh_spy_200_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["UUP", "SMH", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["SMH", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'dollar_cycle_regime', 'symbols': ['UUP', 'SMH', 'IEF', 'SPY'], 'params': {'dollar': 'UUP', 'risk_on': 'SMH', 'risk_off': 'IEF', 'n': 252, 'signal': 'pct', 'thr': 0.15, 'ma': 150, 'lookback': 504, 'scale': False, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
