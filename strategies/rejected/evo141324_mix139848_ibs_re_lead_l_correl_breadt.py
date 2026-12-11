"""Backlog idea #141324 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp7_ibs_reversion_71144; auto57358_lead_lag; sp2_correlation_regime_35656; g_bscaled_multi_200_tqqq_ief | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 141324
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp7_ibs_reversion_71144; auto57358_lead_lag; sp2_correlation_regime_35656; g_bscaled_multi_200_tqqq_ief | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SSO", "HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "SHY", "GLD", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "TLT"]
    trade_symbols = ["SSO", "TQQQ", "IEF", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.16, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 13, 'lookback': 126, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'TQQQ'], 'params': {'members': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF'], 'n': 200, 'target': 'TQQQ', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
