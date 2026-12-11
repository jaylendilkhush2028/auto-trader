"""Backlog idea #237868 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_20_upro_shy; sp11_tug_of_war_regime_133582.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 237868
    family = "blend"
    description = "Random equal-risk blend of 2 market-beating ideas: g_lead_hyg_20_upro_shy; sp11_tug_of_war_regime_133582."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "UPRO", "SHY", "SPY", "QLD"]
    trade_symbols = ["UPRO", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'tug_of_war_regime', 'symbols': ['SPY', 'QLD', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'mode': 'smi', 'ma': 50, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': True}
    overlays = []
