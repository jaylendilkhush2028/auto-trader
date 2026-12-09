"""Backlog idea #29925 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: c5_ov_kelly_g_ratio_xli_xlu_50_qqq_ief; evo1971_evo1928_evo1864_ibs_plain_idx; g_trendvol_spy_100_20_spy_gld.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29925
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: c5_ov_kelly_g_ratio_xli_xlu_50_qqq_ief; evo1971_evo1928_evo1864_ibs_plain_idx; g_trendvol_spy_100_20_spy_gld."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "GLD"]
    trade_symbols = ["QQQ", "IEF", "SPY", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'exit': 1.2}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'trend_and_vol', 'symbols': ['SPY', 'GLD'], 'params': {'on': 'SPY', 'trend': 100, 'n': 20, 'risk_on': ['SPY'], 'risk_off': ['GLD']}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
