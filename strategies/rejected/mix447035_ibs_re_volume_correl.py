"""Backlog idea #447035 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix378212_ibs_reversion; ix376503_volume_reversal; ix399349_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 447035
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix378212_ibs_reversion; ix376503_volume_reversal; ix399349_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "GLD", "TLT", "UPRO", "DIA"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.99, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'k': 2, 'vol_n': 20, 'hi': 1.2, 'lo': 0.7, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'GLD', 'TLT', 'TQQQ', 'UPRO', 'DIA'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 15, 'lookback': 197, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
