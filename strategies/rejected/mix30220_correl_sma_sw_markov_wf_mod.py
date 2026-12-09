"""Backlog idea #30220 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_27895; g_lrs_qqq_150_qqq_gld; sp1_markov_chain_25443; sp1_wf_model_25286.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30220
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_correlation_regime_27895; g_lrs_qqq_150_qqq_gld; sp1_markov_chain_25443; sp1_wf_model_25286."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "QQQ", "GLD", "SMH"]
    trade_symbols = ["SSO", "IEF", "QQQ", "GLD", "SMH"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 10, 'lookback': 252, 'q': 0.85, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'markov_chain', 'symbols': ['SMH'], 'params': {'thr': 0.44, 'window': 625}, 'overlays': [], 'trade_symbols': None}, {'family': 'wf_model', 'symbols': ['SMH'], 'params': {'model': 'lasso', 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
