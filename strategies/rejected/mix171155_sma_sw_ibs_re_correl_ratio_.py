"""Backlog idea #171155 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp9_sma_switch_102729; sp1_ibs_reversion_21425; sp8_correlation_regime_91404; g_ratio_smh_spy_200_tqqq_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 171155
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp9_sma_switch_102729; sp1_ibs_reversion_21425; sp8_correlation_regime_91404; g_ratio_smh_spy_200_tqqq_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SHY", "QLD", "IEF", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "SPY", "SMH"]
    trade_symbols = ["QLD", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'QLD', 'IEF'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'SPY', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 202, 'q': 0.9, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'TQQQ', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
