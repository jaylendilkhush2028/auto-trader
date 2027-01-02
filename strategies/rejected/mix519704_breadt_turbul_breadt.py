"""Backlog idea #519704 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_breadth_style_200_50_tqqq_ief; sp24_turbulence_regime_498318; g_bscaled_style_200_tqqq_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 519704
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_breadth_style_200_50_tqqq_ief; sp24_turbulence_regime_498318; g_bscaled_style_200_tqqq_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY", "TQQQ", "IEF", "IWM", "HYG", "LQD", "TLT", "XLK", "GLD", "SHY"]
    trade_symbols = ["TQQQ", "IEF", "XLK", "GLD", "SHY"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'IEF'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT', 'XLK', 'GLD'], 'params': {'members': ['SPY', 'IWM', 'HYG', 'LQD', 'TLT'], 'lookback': 756, 'smooth': 1, 'rank_n': 252, 'off_q': 0.75, 'on_q': 0.45, 'risk_on': 'XLK', 'risk_off': 'GLD', 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
