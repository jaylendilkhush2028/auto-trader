"""Backlog idea #209838 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp7_volume_reversal_73870; sp2_correlation_regime_34294.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 209838
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp7_volume_reversal_73870; sp2_correlation_regime_34294."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "SPY", "TLT", "TQQQ", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY', 'TLT', 'TQQQ', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'k': 1, 'vol_n': 50, 'hi': 1.75, 'lo': 0.7, 'move': 0.02, 'mode': 'filter', 'hold': 1, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 100, 'freq': 'D'}, 'overlays': ['chandelier'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
