"""Backlog idea #30151 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ratio_xrt_xlp_100_qqq_gld; sp1_ibs_reversion_21168; g_mad_growth_50_100_k2_m; sp1_lead_lag_22501.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30151
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ratio_xrt_xlp_100_qqq_gld; sp1_ibs_reversion_21168; g_mad_growth_50_100_k2_m; sp1_lead_lag_22501."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XRT", "XLP", "QQQ", "GLD", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "HYG", "IEF", "SPY"]
    trade_symbols = ["QQQ", "GLD", "TQQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "IEF"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XRT', 'XLP', 'QQQ', 'GLD'], 'params': {'num': 'XRT', 'den': 'XLP', 'n': 100, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': ['QQQ', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.2, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'xs_ma_distance', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'short': 50, 'long': 100, 'top_k': 2, 'freq': 'M'}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['breakeven', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
