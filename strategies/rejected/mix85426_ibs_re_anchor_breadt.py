"""Backlog idea #85426 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix50738_ibs_reversion; sp2_anchor_52w_38417; sp2_breadth_regime_34030.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85426
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix50738_ibs_reversion; sp2_anchor_52w_38417; sp2_breadth_regime_34030."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "IWM", "GLD", "SPY", "QQQ", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "XLK"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.84, 'max_hold': 9, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.95}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
