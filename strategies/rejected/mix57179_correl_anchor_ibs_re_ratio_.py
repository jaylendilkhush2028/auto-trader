"""Backlog idea #57179 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28075; sp2_anchor_52w_38152; sp1_ibs_reversion_19621; g_ratio_slv_gld_200_sso_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57179
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_correlation_regime_28075; sp2_anchor_52w_38152; sp1_ibs_reversion_19621; g_ratio_slv_gld_200_sso_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "IEF", "IWM", "TLT", "UPRO", "SLV", "GLD", "SSO"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "UPRO", "SSO"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 21, 'lookback': 126, 'q': 0.9, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'anchor_52w', 'symbols': ['IWM', 'TQQQ', 'TLT'], 'params': {'anchor': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'window': 378, 'hist': 'all', 'beta': 0.0, 'mode': 'rank', 'freq': 'W', 'lookback': 504, 'q': 0.3}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['UPRO'], 'params': {'entry': 0.16, 'exit': 0.438, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SLV', 'GLD', 'SSO', 'IEF'], 'params': {'num': 'SLV', 'den': 'GLD', 'n': 200, 'risk_on': ['SSO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}], 'risk_parity': False}
    overlays = []
