"""Backlog idea #505933 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_20_qld_shy; sp24_trend_and_vol_494833; sp10_ibs_reversion_115959; sp24_turbulence_regime_497892 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 505933
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: g_lead_lqd_20_qld_shy; sp24_trend_and_vol_494833; sp10_ibs_reversion_115959; sp24_turbulence_regime_497892 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QLD", "SHY", "SPY", "QQQ", "GLD", "TQQQ", "IWM", "EFA", "EEM", "SMH", "IEF"]
    trade_symbols = ["QLD", "SHY", "SPY", "QQQ", "GLD", "TQQQ", "SMH", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QLD', 'SHY'], 'params': {'leader': 'LQD', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'QQQ', 'SHY', 'GLD', 'TQQQ'], 'params': {'on': 'SPY', 'trend': 100, 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'long_n': 174}, 'overlays': ['crash_vol', 'atr_size'], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'turbulence_regime', 'symbols': ['SPY', 'IWM', 'EFA', 'EEM', 'SMH', 'IEF'], 'params': {'members': ['SPY', 'IWM', 'EFA', 'EEM'], 'lookback': 756, 'smooth': 42, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'IEF', 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}], 'risk_parity': False}
    overlays = ['crash_vol']
