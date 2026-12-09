"""Backlog idea #30104 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo9773_g_lead_hyg_40_xlk_tlt; g_rsi_smh_2_20_70_200; sp1_ratio_regime_22730.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 30104
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo9773_g_lead_hyg_40_xlk_tlt; g_rsi_smh_2_20_70_200; sp1_ratio_regime_22730."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "TLT", "SPY", "SMH", "XLI", "XLU", "QQQ", "IEF", "TQQQ"]
    trade_symbols = ["XLK", "TLT", "SMH", "TQQQ", "IEF"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['XLK'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['XLK', 'TLT']}, {'family': 'rsi_reversion', 'symbols': ['SMH'], 'params': {'n': 2, 'entry': 20, 'exit': 70, 'trend': 200}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QQQ', 'IEF', 'TQQQ'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}, 'overlays': ['kelly'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': True}
    overlays = []
