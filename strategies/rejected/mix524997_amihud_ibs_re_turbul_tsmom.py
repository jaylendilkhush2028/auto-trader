"""Backlog idea #524997 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto490006_amihud_regime; sp25_ibs_reversion_513191; sp24_turbulence_regime_498413; g_tsmom_tqqq_189_0_m.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 524997
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto490006_amihud_regime; sp25_ibs_reversion_513191; sp24_turbulence_regime_498413; g_tsmom_tqqq_189_0_m."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SMH", "GLD", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD"]
    trade_symbols = ["TQQQ", "GLD", "XLK", "QLD", "XLP"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.144, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 126, 'smooth': 1, 'rank_n': 504, 'off_q': 0.9, 'on_q': 0.8, 'risk_on': 'QLD', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'XLP']}, {'family': 'tsmom', 'symbols': ['TQQQ'], 'params': {'n': 189, 'skip': 0, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
