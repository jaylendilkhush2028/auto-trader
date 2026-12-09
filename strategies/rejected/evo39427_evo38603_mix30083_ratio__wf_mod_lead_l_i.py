"""Backlog idea #39427 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: c5_ov_kelly_g_ratio_xli_xlu_50_qqq_ief; sp1_wf_model_26668; sp1_lead_lag_23676; sp1_ibs_reversion_21271 | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 39427
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: c5_ov_kelly_g_ratio_xli_xlu_50_qqq_ief; sp1_wf_model_26668; sp1_lead_lag_23676; sp1_ibs_reversion_21271 | mutation: add overlay (only while SPY is above its 200-day) | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLI", "XLU", "QQQ", "IEF", "SPY", "HYG", "XLK"]
    trade_symbols = ["QQQ", "IEF", "SPY", "XLK"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'wf_model', 'symbols': ['SPY'], 'params': {'model': 'lda', 'thr': 0.22, 'min_train': 350}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'market_trend', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.16, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['market_trend', 'crash_vol']
