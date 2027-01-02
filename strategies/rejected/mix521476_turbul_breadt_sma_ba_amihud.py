"""Backlog idea #521476 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp24_turbulence_regime_498208; g_breadth_style_200_50_tqqq_ief; g_band_tqqq_200_0p03; auto490006_amihud_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521476
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp24_turbulence_regime_498208; g_breadth_style_200_50_tqqq_ief; g_band_tqqq_200_0p03; auto490006_amihud_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "IEF", "IWM", "SMH", "GLD"]
    trade_symbols = ["SSO", "XLU", "TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 126, 'smooth': 1, 'rank_n': 252, 'off_q': 0.7, 'on_q': 0.6, 'risk_on': 'SSO', 'risk_off': 'XLU', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'XLU']}, {'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_band', 'symbols': ['TQQQ'], 'params': {'n': 200, 'band': 0.03}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
