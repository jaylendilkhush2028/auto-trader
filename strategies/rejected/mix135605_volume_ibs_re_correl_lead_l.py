"""Backlog idea #135605 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp6_volume_reversal_69386; sp1_ibs_reversion_20874; sp2_correlation_regime_35391; auto53602_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135605
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp6_volume_reversal_69386; sp1_ibs_reversion_20874; sp2_correlation_regime_35391; auto53602_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "SHY", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "HYG", "IEF", "GLD"]
    trade_symbols = ["UPRO", "SHY", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'volume_reversal', 'symbols': ['IWM', 'UPRO', 'SHY'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'SHY', 'k': 5, 'vol_n': 50, 'hi': 1.2, 'lo': 0.9, 'move': 0.005, 'mode': 'dip', 'hold': 2, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.105, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 403, 'q': 0.99, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'IEF', 'SHY', 'GLD'], 'params': {'leader': 'HYG', 'n': 14, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
