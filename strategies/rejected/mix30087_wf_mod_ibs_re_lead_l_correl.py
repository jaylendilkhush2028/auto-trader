"""Backlog idea #30087 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_wf_model_24629; g_ibs_xlk_0p2_0p8_10_0; evo9915_evo9724_g_lead_hyg_40_xlk_ief; sp1_correlation_regime_28018.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30087
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_wf_model_24629; g_ibs_xlk_0p2_0p8_10_0; evo9915_evo9724_g_lead_hyg_40_xlk_ief; sp1_correlation_regime_28018."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "XLK", "HYG", "IEF", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ"]
    trade_symbols = ["SPY", "XLK", "IEF", "QQQ"]
    params = {'parts': [{'family': 'wf_model', 'symbols': ['SPY'], 'params': {'model': 'lda', 'thr': 0.44, 'refit': 158, 'train': 1250, 'min_train': 400}, 'overlays': [], 'trade_symbols': None}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.2, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 60, 'risk_on': ['XLK'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QQQ', 'risk_off': 'IEF', 'n': 15, 'lookback': 504, 'q': 0.85, 'trend': 150, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
