"""Backlog idea #325355 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_sma_tqqq_250_w; sp18_trend_and_vol_214161; sp18_sma_switch_213850; sp12_amihud_regime_146796.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 325355
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_sma_tqqq_250_w; sp18_trend_and_vol_214161; sp18_sma_switch_213850; sp12_amihud_regime_146796."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "GLD", "IWM", "QLD", "QQQ", "UPRO", "TLT"]
    trade_symbols = ["TQQQ", "SPY", "GLD", "IWM", "QLD", "QQQ", "TLT"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['TQQQ'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD', 'IWM', 'QLD'], 'params': {'on': 'SPY', 'trend': 70, 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['SPY', 'TQQQ', 'GLD', 'QQQ'], 'params': {'on': 'SPY', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
