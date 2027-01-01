"""Backlog idea #431850 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: ix378153_ratio_regime; ix378212_ibs_reversion; ix376492_risk_appetite_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 431850
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: ix378153_ratio_regime; ix378212_ibs_reversion; ix376492_risk_appetite_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "XLK", "GLD", "SHY", "UPRO", "IEF", "TQQQ", "SPY", "QQQ", "IWM", "EEM", "HYG", "TLT", "SMH"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'XLK', 'GLD', 'SHY', 'UPRO', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 62, 'risk_on': ['UPRO'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'risk_appetite_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY', 'SMH', 'GLD'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EEM', 'HYG', 'IEF', 'TLT', 'SHY'], 'risk_on': 'SMH', 'risk_off': 'GLD', 'ret_n': 101, 'vol_n': 126, 'smooth': 5, 'mode': 'scale', 'thr': -0.1, 'lookback': 252, 'q': 0.1, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'GLD']}], 'risk_parity': True}
    overlays = []
