"""Backlog idea #152425 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73381; sp8_correlation_regime_90311; sp1_ibs_reversion_18807.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152425
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp7_volume_reversal_73381; sp8_correlation_regime_90311; sp1_ibs_reversion_18807."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "TLT", "SHY", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "DIA", "TQQQ"]
    trade_symbols = ["XLK", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['SPY', 'XLK', 'TLT', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'XLK', 'risk_off': 'SHY', 'k': 10, 'vol_n': 25, 'hi': 1.3, 'lo': 0.49, 'move': 0.02, 'mode': 'filter', 'hold': 5, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
