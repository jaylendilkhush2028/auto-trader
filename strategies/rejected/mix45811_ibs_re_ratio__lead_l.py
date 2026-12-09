"""Backlog idea #45811 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo13507_evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0; g_ratio_xli_xlu_50_qld_ief; sp1_lead_lag_23599.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 45811
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo13507_evo9942_evo9734_g_ibs_smh_0p1_0p7_10_0; g_ratio_xli_xlu_50_qld_ief; sp1_lead_lag_23599."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "XLI", "XLU", "QLD", "IEF", "HYG", "XLK", "TLT", "SPY"]
    trade_symbols = ["SMH", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.1125, 'exit': 0.7, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'QLD', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'TLT', 'SPY', 'IEF', 'QLD'], 'params': {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
