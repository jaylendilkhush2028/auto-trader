"""Backlog idea #45715 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20362; g_lead_xly_20_sso_ief; sp1_correlation_regime_28447; sp1_markov_chain_26666.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45715
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_ibs_reversion_20362; g_lead_xly_20_sso_ief; sp1_correlation_regime_28447; sp1_markov_chain_26666."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLY", "SSO", "IEF", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "TQQQ", "SHY", "QLD"]
    trade_symbols = ["XLK", "SSO", "IEF", "TQQQ", "SHY", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.876, 'max_hold': 20, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XLY', 'SSO', 'IEF'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 10, 'lookback': 252, 'q': 0.9, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'markov_chain', 'symbols': ['QLD'], 'params': {'thr': 0.44}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
