"""Backlog idea #38711 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20480; sp1_lead_lag_22932; sp1_correlation_regime_29358.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38711
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp1_ibs_reversion_20480; sp1_lead_lag_22932; sp1_correlation_regime_29358."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "LQD", "QQQ", "SHY", "IWM", "QLD", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "GLD"]
    trade_symbols = ["SMH", "QLD", "SHY", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.15, 'exit': 0.7, 'max_hold': 15, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'IWM', 'QLD', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'GLD', 'n': 63, 'lookback': 126, 'q': 0.6, 'trend': 200, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}], 'risk_parity': True}
    overlays = []
