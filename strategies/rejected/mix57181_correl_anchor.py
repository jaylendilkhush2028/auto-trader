"""Backlog idea #57181 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: sp2_correlation_regime_35504; ix56542_anchor_52w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57181
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: sp2_correlation_regime_35504; ix56542_anchor_52w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "SPY", "QLD", "DIA", "SMH", "SHY"]
    trade_symbols = ["QLD", "SMH", "SHY"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SPY', 'QLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 15, 'lookback': 504, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD']}, {'family': 'anchor_52w', 'symbols': ['DIA', 'SMH', 'SHY'], 'params': {'anchor': 'DIA', 'risk_on': 'SMH', 'risk_off': 'SHY', 'window': 126, 'hist': 756, 'beta': 1.0, 'mode': 'level', 'freq': 'D', 'thr': 0.88, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['SMH', 'SHY']}], 'risk_parity': True}
    overlays = []
