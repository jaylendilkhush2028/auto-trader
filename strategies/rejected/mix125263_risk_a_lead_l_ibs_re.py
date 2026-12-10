"""Backlog idea #125263 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp10_risk_appetite_regime_120291; auto57623_lead_lag; auto57370_ibs_reversion.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 125263
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp10_risk_appetite_regime_120291; auto57623_lead_lag; auto57370_ibs_reversion."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EEM", "EFA", "HYG", "LQD", "IEF", "TLT", "SHY", "GLD", "XLK", "TQQQ"]
    trade_symbols = ["XLK", "GLD", "TQQQ", "TLT"]
    params = {'parts': [{'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD', 'XLK'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'EFA', 'HYG', 'LQD', 'IEF', 'TLT', 'SHY', 'GLD'], 'risk_on': 'XLK', 'risk_off': 'GLD', 'ret_n': 21, 'vol_n': 63, 'smooth': 1, 'mode': 'scale', 'thr': 0.0, 'lookback': 252, 'q': 0.1, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'TQQQ', 'TLT'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.131, 'exit': 0.99, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
