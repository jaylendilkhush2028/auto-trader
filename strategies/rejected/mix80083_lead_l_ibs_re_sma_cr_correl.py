"""Backlog idea #80083 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22820; auto57386_ibs_reversion; g_cross_tqqq_100_200; sp5_correlation_regime_50113.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 80083
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_22820; auto57386_ibs_reversion; g_cross_tqqq_100_200; sp5_correlation_regime_50113."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "SHY", "GLD", "TQQQ", "QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "UPRO"]
    trade_symbols = ["TQQQ", "GLD", "QLD", "UPRO", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'GLD', 'TQQQ'], 'params': {'leader': 'LQD', 'n': 132, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.105, 'exit': 0.8, 'max_hold': 6, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'sma_cross', 'symbols': ['TQQQ'], 'params': {'fast': 100, 'slow': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'IWM', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 13, 'lookback': 252, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': True}
    overlays = []
