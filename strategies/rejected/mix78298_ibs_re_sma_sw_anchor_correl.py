"""Backlog idea #78298 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: auto57665_ibs_reversion; sp6_sma_switch_61586; sp2_anchor_52w_38041; sp1_correlation_regime_27756.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 78298
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: auto57665_ibs_reversion; sp6_sma_switch_61586; sp2_anchor_52w_38041; sp1_correlation_regime_27756."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "SPY", "QQQ", "UPRO", "SHY", "XLK", "IWM", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["TQQQ", "XLK", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.16, 'exit': 0.96, 'max_hold': 6, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'UPRO', 'SHY', 'XLK'], 'params': {'on': 'QQQ', 'n': 450, 'risk_on': ['XLK'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'window': 252, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'D', 'lookback': 756, 'q': 0.4}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': False}
    overlays = []
