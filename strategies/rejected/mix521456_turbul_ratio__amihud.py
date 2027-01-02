"""Backlog idea #521456 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498233; g_ratio_smh_spy_200_tqqq_ief; auto490006_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521456
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498233; g_ratio_smh_spy_200_tqqq_ief; auto490006_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "IEF", "SMH", "SPY", "TQQQ", "IWM", "GLD"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 504, 'smooth': 10, 'rank_n': 252, 'off_q': 0.9, 'on_q': 0.7, 'risk_on': 'QLD', 'risk_off': 'IEF', 'trend': 200, 'freq': 'M'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
