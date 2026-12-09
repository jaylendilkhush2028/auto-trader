"""Backlog idea #30222 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: evo16774_c5_ov_kelly_g_lead_hyg_40_xlk_ief; sp1_ibs_reversion_18865; sp1_ratio_regime_24188; sp1_wf_model_25805.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30222
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: evo16774_c5_ov_kelly_g_lead_hyg_40_xlk_ief; sp1_ibs_reversion_18865; sp1_ratio_regime_24188; sp1_wf_model_25805."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "QQQ", "XLI", "XLU", "SHY", "QLD"]
    trade_symbols = ["XLK", "IEF", "QQQ", "QLD", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QQQ'], 'params': {'entry': 0.15, 'max_hold': 10}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'SHY', 'QLD'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': ['kelly'], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'wf_model', 'symbols': ['QQQ'], 'params': {'model': 'lda', 'train': 1250, 'thr': 0.275}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': False}
    overlays = []
