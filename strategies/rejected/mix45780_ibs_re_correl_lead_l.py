"""Backlog idea #45780 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19782; sp1_correlation_regime_29122; sp1_lead_lag_23329.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45780
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp1_ibs_reversion_19782; sp1_correlation_regime_29122; sp1_lead_lag_23329."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "HYG", "TLT", "SPY", "IEF", "UPRO"]
    trade_symbols = ["QLD", "SSO", "UPRO", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.188, 'exit': 0.7, 'max_hold': 5, 'trend': 0}, 'overlays': ['scale_out'], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'cash', 'n': 10, 'lookback': 252, 'q': 0.7, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'UPRO'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['UPRO', 'IEF']}], 'risk_parity': False}
    overlays = []
