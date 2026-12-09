"""Backlog idea #38765 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_band_qld_200_0p01; sp1_correlation_regime_29534; sp1_ibs_reversion_19785; sp1_lead_lag_22558.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38765
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_band_qld_200_0p01; sp1_correlation_regime_29534; sp1_ibs_reversion_19785; sp1_lead_lag_22558."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "IEF", "HYG", "TLT", "SPY", "SHY", "GLD"]
    trade_symbols = ["QLD", "SSO", "IEF", "XLK", "GLD"]
    params = {'parts': [{'family': 'sma_band', 'symbols': ['QLD'], 'params': {'n': 200, 'band': 0.01}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'IEF', 'n': 30, 'lookback': 504, 'q': 0.75, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SSO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'IEF', 'GLD'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'GLD']}], 'risk_parity': False}
    overlays = []
