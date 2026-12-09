"""Backlog idea #38631 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: evo9900_evo9757_g_lead_hyg_40_qqq_tlt; sp1_ibs_reversion_18687; sp1_ratio_regime_22319; sp1_wf_model_26008 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38631
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: evo9900_evo9757_g_lead_hyg_40_qqq_tlt; sp1_ibs_reversion_18687; sp1_ratio_regime_22319; sp1_wf_model_26008 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "QQQ", "TLT", "SPY", "SMH", "XLI", "XLU", "IEF"]
    trade_symbols = ["QQQ", "TLT", "SMH"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'TLT', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 7, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TLT'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 112, 'risk_on': ['QQQ'], 'risk_off': ['TLT']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'wf_model', 'symbols': ['QQQ'], 'params': {'model': 'ensemble', 'thr': 0.385}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
