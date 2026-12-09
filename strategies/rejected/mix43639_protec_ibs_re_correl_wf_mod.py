"""Backlog idea #43639 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp3_protective_aa_41954; sp1_ibs_reversion_19699; sp1_correlation_regime_27835; sp1_wf_model_27252.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43639
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp3_protective_aa_41954; sp1_ibs_reversion_19699; sp1_correlation_regime_27835; sp1_wf_model_27252."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "TQQQ", "XLF", "XLE", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF", "SHY", "TQQQ"]
    params = {'parts': [{'family': 'protective_aa', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM', 'IEF', 'SHY'], 'params': {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['SHY'], 'top_k': 3, 'protection': 2, 'n': 316}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.158, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'logistic', 'thr': 0.44}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
