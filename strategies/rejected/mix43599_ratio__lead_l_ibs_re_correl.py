"""Backlog idea #43599 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_ratio_xli_xlu_200_qld_ief; sp1_lead_lag_21815; sp1_ibs_reversion_18839; sp1_correlation_regime_29244.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43599
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_ratio_xli_xlu_200_qld_ief; sp1_lead_lag_21815; sp1_ibs_reversion_18839; sp1_correlation_regime_29244."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QLD", "IEF", "HYG", "XLK", "TLT", "SPY", "SSO", "XLF", "XLE", "XLV", "XLY", "XLP", "XLB", "UPRO"]
    trade_symbols = ["QLD", "IEF", "SSO", "UPRO"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['SSO'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'UPRO', 'risk_off': 'IEF', 'n': 15, 'lookback': 126, 'q': 0.9, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
