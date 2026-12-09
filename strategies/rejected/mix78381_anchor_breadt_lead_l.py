"""Backlog idea #78381 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp2_anchor_52w_37974; auto53606_breadth_regime; sp1_lead_lag_23489.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78381
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp2_anchor_52w_37974; auto53606_breadth_regime; sp1_lead_lag_23489."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "TQQQ", "TLT", "SPY", "QQQ", "EFA", "EEM", "VNQ", "DBC", "GLD", "IEF", "XLK", "HYG"]
    trade_symbols = ["TQQQ", "TLT", "GLD", "IEF"]
    params = {'parts': [{'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 252, 'hist': 1260, 'beta': 0.75, 'mode': 'rank', 'freq': 'D', 'lookback': 504, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 125, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
