"""Backlog idea #30210 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_sma_smh_200_w; sp1_lead_lag_24050; sp1_correlation_regime_29710; sp1_ibs_reversion_21276.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30210
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_sma_smh_200_w; sp1_lead_lag_24050; sp1_correlation_regime_29710; sp1_ibs_reversion_21276."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "SHY", "SPY", "GLD", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["SMH", "QQQ", "GLD", "SPY", "SHY"]
    params = {'parts': [{'family': 'sma_trend', 'symbols': ['SMH'], 'params': {'n': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'GLD'], 'params': {'leader': 'HYG', 'n': 66, 'risk_on': ['QQQ'], 'risk_off': ['GLD'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'SHY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'SHY', 'n': 10, 'lookback': 504, 'q': 0.8, 'trend': 100, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 16, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
