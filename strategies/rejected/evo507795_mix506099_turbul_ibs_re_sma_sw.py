"""Backlog idea #507795 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498083; ix481785_ibs_reversion; sp24_sma_switch_495134 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507795
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_turbulence_regime_498083; ix481785_ibs_reversion; sp24_sma_switch_495134 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "TLT", "GLD", "SSO", "TQQQ", "QQQ", "IWM", "QLD"]
    trade_symbols = ["SSO", "GLD", "TQQQ", "QLD"]
    params = {'parts': [{'family': 'turbulence_regime', 'symbols': ['SPY', 'TLT', 'GLD', 'SSO'], 'params': {'members': ['SPY', 'TLT', 'GLD'], 'lookback': 252, 'smooth': 5, 'rank_n': 756, 'off_q': 0.9, 'on_q': 0.8, 'risk_on': 'SSO', 'risk_off': 'GLD', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SSO', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'IWM', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = ['crash_vol']
