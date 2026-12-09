"""Backlog idea #76284 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix54673_ibs_reversion; evo13494_g_ratio_xli_xlu_50_tqqq_shy; sp6_sma_band_61449.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76284
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix54673_ibs_reversion; evo13494_g_ratio_xli_xlu_50_tqqq_shy; sp6_sma_band_61449."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLI", "XLU", "SHY", "SPY", "QQQ"]
    trade_symbols = ["TQQQ", "SHY", "QQQ"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'exit': 0.64}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'SHY', 'SPY'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'sma_band', 'symbols': ['QQQ'], 'params': {'n': 112, 'band': 0.014}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
