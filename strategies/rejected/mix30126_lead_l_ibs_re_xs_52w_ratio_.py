"""Backlog idea #30126 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23583; sp1_ibs_reversion_20558; g_nearhigh_growth_k3_m_0; sp1_ratio_regime_22847.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30126
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23583; sp1_ibs_reversion_20558; g_nearhigh_growth_k3_m_0; sp1_ratio_regime_22847."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "XLK", "IEF", "QQQ", "SMH", "XLY", "XLV", "IWM", "SPY", "GLD", "QLD"]
    trade_symbols = ["SMH", "IEF", "XLK", "QQQ", "XLY", "XLV", "IWM", "QLD", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'XLK', 'IEF', 'QQQ', 'SMH'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['SMH'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SMH', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'exit': 0.8}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'xs_52w_high', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'top_k': 3, 'freq': 'M', 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'GLD', 'QLD'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 100, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': False}
    overlays = []
