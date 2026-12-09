"""Backlog idea #43508 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ibs_smh_0p1_0p7_10_0; sp1_correlation_regime_29392; sp1_lead_lag_21908 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43508
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ibs_smh_0p1_0p7_10_0; sp1_correlation_regime_29392; sp1_lead_lag_21908 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TLT", "HYG", "SPY", "SHY", "QLD"]
    trade_symbols = ["SMH", "TLT", "QLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SMH', 'risk_off': 'TLT', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 150, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'SHY', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
