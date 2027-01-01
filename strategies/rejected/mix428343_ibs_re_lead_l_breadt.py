"""Backlog idea #428343 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: ix369413_ibs_reversion; g_lead_hyg_20_qld_shy; g_breadth_industries_200_50_qld_shy.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428343
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: ix369413_ibs_reversion; g_lead_hyg_20_qld_shy; g_breadth_industries_200_50_qld_shy."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QLD", "HYG", "SHY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = ["QLD", "SHY"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['QLD'], 'params': {'entry': 0.16, 'exit': 0.7, 'max_hold': 8, 'trend': 0}, 'overlays': ['breakeven', 'market_trend'], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'QLD', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'breadth_regime', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'SHY'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'threshold': 0.5, 'risk_on': ['QLD'], 'risk_off': ['SHY']}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}], 'risk_parity': False}
    overlays = []
