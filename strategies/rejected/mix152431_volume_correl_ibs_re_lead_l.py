"""Backlog idea #152431 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp7_volume_reversal_73603; auto57440_correlation_regime; sp7_ibs_reversion_70696; sp7_lead_lag_71433.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 152431
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp7_volume_reversal_73603; auto57440_correlation_regime; sp7_ibs_reversion_70696; sp7_lead_lag_71433."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["DIA", "SPY", "SHY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT", "HYG", "IEF", "QLD"]
    trade_symbols = ["SPY", "SHY", "TQQQ", "TLT", "IEF"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['DIA', 'SPY', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'SPY', 'risk_off': 'SHY', 'k': 2, 'vol_n': 50, 'hi': 1.3, 'lo': 0.448, 'move': 0.02, 'mode': 'filter', 'hold': 2, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 13, 'lookback': 32, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.25, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'SPY', 'IEF', 'QLD', 'XLK', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
