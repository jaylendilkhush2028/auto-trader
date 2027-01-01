"""Backlog idea #431836 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix376492_risk_appetite_regime; g_sma_qld_250_w; g_lead_hyg_20_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431836
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix376492_risk_appetite_regime; g_sma_qld_250_w; g_lead_hyg_20_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EEM", "HYG", "IEF", "TLT", "SHY", "SMH", "GLD", "QLD", "TQQQ"]
    trade_symbols = ["SMH", "GLD", "QLD", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'SMH', 'GLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'ret_n': 101, 'vol_n': 126, 'smooth': 5, 'mode': 'scale', 'thr': -0.1, 'lookback': 252, 'q': 0.1, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}, {'family': 'sma_trend', 'symbols': ['QLD'], 'params': {'n': 250, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
