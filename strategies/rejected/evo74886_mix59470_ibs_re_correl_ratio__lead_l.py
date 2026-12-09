"""Backlog idea #74886 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_21222; sp2_correlation_regime_34690; g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_23270 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 74886
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_ibs_reversion_21222; sp2_correlation_regime_34690; g_ratio_xli_xlu_50_tqqq_ief; sp1_lead_lag_23270 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SHY", "IEF", "LQD", "QQQ", "TLT", "UPRO", "QLD", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "IEF", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.1, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 9, 'lookback': 189, 'q': 0.8, 'trend': 0, 'freq': 'W'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'TQQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'UPRO', 'QLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = ['market_trend']
