"""Backlog idea #428303 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix371092_amihud_regime; ix369405_ibs_reversion; sp14_correlation_regime_166978.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428303
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix371092_amihud_regime; ix369405_ibs_reversion; sp14_correlation_regime_166978."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "UPRO", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "TQQQ"]
    trade_symbols = ["UPRO", "TQQQ"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'UPRO'], 'params': {'gauge': 'SPY', 'risk_on': 'UPRO', 'risk_off': 'cash', 'n': 42, 'lookback': 315, 'q': 0.8, 'mode': 'rebound', 'trend': 30, 'freq': 'W', 'fast': 3}, 'overlays': ['market_trend'], 'trade_symbols': ['UPRO']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.3, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': ['scale_out', 'atr_filter'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}], 'risk_parity': False}
    overlays = []
