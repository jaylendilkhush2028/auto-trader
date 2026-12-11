"""Backlog idea #161158 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: auto53678_correlation_regime; sp1_ibs_reversion_18807; sp7_volume_reversal_74158; auto57782_lead_lag | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 161158
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: auto53678_correlation_regime; sp1_ibs_reversion_18807; sp7_volume_reversal_74158; auto57782_lead_lag | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "SHY", "GLD", "TQQQ", "QLD", "IEF", "HYG", "QQQ", "TLT", "UPRO"]
    trade_symbols = ["TQQQ", "SHY", "QLD", "TLT"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'volume_reversal', 'symbols': ['SPY', 'QLD', 'IEF', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'SHY', 'k': 1, 'vol_n': 50, 'hi': 2.0, 'lo': 0.7, 'move': 0.0, 'mode': 'filter', 'hold': 10, 'trend': 50, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'TLT', 'UPRO', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
