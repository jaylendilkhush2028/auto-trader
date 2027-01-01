"""Backlog idea #434735 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371129_lead_lag; ix374692_policy_stance_regime; g_breadth_multi_200_50_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434735
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371129_lead_lag; ix374692_policy_stance_regime; g_breadth_multi_200_50_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLY", "QLD", "IEF", "BIL", "XLP", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "TQQQ"]
    trade_symbols = ["QLD", "IEF", "QQQ", "XLP", "TQQQ"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'XLY', 'QLD', 'IEF'], 'params': {'leader': 'HYG', 'n': 64, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'chandelier'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QQQ', 'XLP'], 'params': {'gauge': 'both', 'risk_on': 'QQQ', 'risk_off': 'XLP', 'n': 63, 'signal': 'ret', 'thr': 0.008, 'lookback': 252, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLP']}, {'family': 'breadth_regime', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'threshold': 0.5, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
