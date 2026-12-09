"""Backlog idea #45741 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp3_sma_switch_42268; sp1_correlation_regime_29045; sp1_wf_model_25390; sp1_ibs_reversion_19645.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45741
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp3_sma_switch_42268; sp1_correlation_regime_29045; sp1_wf_model_25390; sp1_ibs_reversion_19645."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QLD", "SMH", "TQQQ"]
    trade_symbols = ["XLK", "GLD", "QLD", "SMH", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['SPY', 'XLK', 'GLD'], 'params': {'on': 'SPY', 'n': 200, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QLD', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'GLD', 'n': 63, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD', 'GLD']}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lda', 'thr': 0.44, 'min_train': 250}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ', 'SPY'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 5, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}], 'risk_parity': True}
    overlays = []
