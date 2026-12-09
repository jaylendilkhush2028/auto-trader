"""Backlog idea #83677 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp4_ibs_reversion_43702; sp6_sma_switch_62342; sp5_correlation_regime_50113.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 83677
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp4_ibs_reversion_43702; sp6_sma_switch_62342; sp5_correlation_regime_50113."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "QQQ", "SHY", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IWM", "UPRO"]
    trade_symbols = ["TQQQ", "QQQ", "GLD", "UPRO", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.8, 'max_hold': 4, 'trend': 0}, 'overlays': ['time_exit'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'SHY', 'GLD'], 'params': {'on': 'QQQ', 'n': 237, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY', 'IWM', 'UPRO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'SHY', 'n': 13, 'lookback': 252, 'q': 0.9, 'trend': 150, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
