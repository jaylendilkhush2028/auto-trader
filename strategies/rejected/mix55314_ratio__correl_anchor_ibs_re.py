"""Backlog idea #55314 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_slv_gld_200_upro_ief; sp2_correlation_regime_34282; sp2_anchor_52w_37839; sp1_ibs_reversion_20335.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 55314
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_slv_gld_200_upro_ief; sp2_correlation_regime_34282; sp2_anchor_52w_37839; sp1_ibs_reversion_20335."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SLV", "GLD", "UPRO", "IEF", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "QLD"]
    trade_symbols = ["UPRO", "IEF", "QLD", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SLV', 'GLD', 'UPRO', 'IEF'], 'params': {'num': 'SLV', 'den': 'GLD', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 12, 'lookback': 252, 'q': 0.75, 'trend': 100, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'QLD', 'GLD'], 'params': {'anchor': 'IWM', 'risk_on': 'QLD', 'risk_off': 'GLD', 'window': 252, 'hist': 'all', 'beta': 0.25, 'mode': 'rank', 'freq': 'W', 'lookback': 756, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
