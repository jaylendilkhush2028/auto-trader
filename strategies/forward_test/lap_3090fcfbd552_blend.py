"""Backlog idea #29915 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: g_ratio_iwm_spy_100_xlk_tlt; evo9754_g_lead_hyg_40_xlk_shy; evo9545_g_ibs_qqq_0p1_0p8_10_0; g_rsi_smh_2_20_80_0.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 29915
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: g_ratio_iwm_spy_100_xlk_tlt; evo9754_g_lead_hyg_40_xlk_shy; evo9545_g_ibs_qqq_0p1_0p8_10_0; g_rsi_smh_2_20_80_0."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "SPY", "XLK", "TLT", "HYG", "SHY", "QQQ", "SMH"]
    trade_symbols = ["XLK", "TLT", "SHY", "QQQ", "SMH"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['IWM', 'SPY', 'XLK', 'TLT'], 'params': {'num': 'IWM', 'den': 'SPY', 'n': 100, 'risk_on': ['XLK'], 'risk_off': ['TLT']}, 'overlays': [], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'rsi_reversion', 'symbols': ['SMH'], 'params': {'n': 2, 'entry': 20, 'exit': 80, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
