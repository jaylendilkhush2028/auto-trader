"""Backlog idea #236293 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133582; g_ratio_xhb_spy_200_upro_ief; g_lead_hyg_20_upro_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 236293
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp11_tug_of_war_regime_133582; g_ratio_xhb_spy_200_upro_ief; g_lead_hyg_20_upro_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "QLD", "SHY", "XHB", "UPRO", "IEF", "HYG"]
    trade_symbols = ["QLD", "SHY", "UPRO", "IEF"]
    params = {'parts': [{'family': 'tug_of_war_regime', 'symbols': ['SPY', 'QLD', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'QLD', 'risk_off': 'SHY', 'n': 10, 'mode': 'smi', 'ma': 50, 'thr': 0.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'UPRO', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 200, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'SHY']}], 'risk_parity': False}
    overlays = []
