"""Backlog idea #136644 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp8_correlation_regime_91269; sp7_ibs_reversion_69887; sp1_lead_lag_23087; sp6_volume_reversal_69358 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 136644
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp8_correlation_regime_91269; sp7_ibs_reversion_69887; sp1_lead_lag_23087; sp6_volume_reversal_69358 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "UPRO", "SPY", "GLD", "HYG", "QQQ", "SHY", "TLT", "SMH"]
    trade_symbols = ["UPRO", "GLD", "TQQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF', 'UPRO', 'SPY', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.225, 'exit': 0.8, 'max_hold': 2, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'SMH', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'SMH', 'risk_off': 'TLT', 'k': 3, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 2, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}], 'risk_parity': True}
    overlays = ['market_trend']
