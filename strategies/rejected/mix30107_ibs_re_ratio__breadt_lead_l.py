"""Backlog idea #30107 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_19965; sp1_ratio_regime_22868; auto14374_breadth_regime; sp1_lead_lag_21709.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30107
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_19965; sp1_ratio_regime_22868; auto14374_breadth_regime; sp1_lead_lag_21709."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLI", "XLU", "SPY", "GLD", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT", "IEF", "QLD", "SHY", "UPRO", "LQD"]
    trade_symbols = ["XLK", "SPY", "GLD", "UPRO", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.25, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'GLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 780, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'QLD', 'SHY', 'UPRO'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.6, 'risk_on': ['UPRO'], 'risk_off': ['SHY']}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'XLK'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}], 'risk_parity': False}
    overlays = []
