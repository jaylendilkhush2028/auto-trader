"""Backlog idea #30156 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: c5_ov_kelly_evo9769_g_ibs_smh_0p3_0p8_10_0; sp1_lead_lag_23282; g_volreg_qqq_20_504_xlk_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30156
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: c5_ov_kelly_evo9769_g_ibs_smh_0p3_0p8_10_0; sp1_lead_lag_23282; g_volreg_qqq_20_504_xlk_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "HYG", "QQQ", "IEF", "SPY", "XLK", "GLD"]
    trade_symbols = ["SMH", "XLK", "IEF", "QQQ", "GLD"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.3, 'exit': 0.4, 'max_hold': 10, 'trend': 0}, 'overlays': ['kelly'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'XLK'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'vol_regime', 'symbols': ['QQQ', 'XLK', 'GLD'], 'params': {'on': 'QQQ', 'n': 20, 'long_n': 504, 'risk_on': ['XLK'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
