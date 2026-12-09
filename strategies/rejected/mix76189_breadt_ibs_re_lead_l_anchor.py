"""Backlog idea #76189 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp2_breadth_regime_34030; ix54705_ibs_reversion; auto57234_lead_lag; auto57802_anchor_52w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 76189
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp2_breadth_regime_34030; ix54705_ibs_reversion; auto57234_lead_lag; auto57802_anchor_52w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "XLK", "TQQQ", "QLD", "HYG"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "TLT"]
    params = {'parts': [{'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'XLK', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 100, 'threshold': 0.4, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'window': 252, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'D', 'lookback': 756, 'q': 0.4, 'thr': 0.76}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
