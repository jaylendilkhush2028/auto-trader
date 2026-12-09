"""Backlog idea #43662 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: evo30002_sp1_ibs_reversion_21271; sp1_lead_lag_23317; g_bscaled_industries_200_qld_ief.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 43662
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: evo30002_sp1_ibs_reversion_21271; sp1_lead_lag_23317; g_bscaled_industries_200_qld_ief."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "LQD", "QQQ", "SHY", "UPRO", "SPY", "SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB", "QLD", "IEF"]
    trade_symbols = ["XLK", "UPRO", "SHY", "QLD", "IEF"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.24, 'exit': 0.875, 'max_hold': 7, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'XLK', 'UPRO', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['UPRO', 'SHY']}, {'family': 'breadth_scaled', 'symbols': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB', 'QLD', 'IEF'], 'params': {'members': ['SMH', 'XBI', 'KRE', 'XHB', 'XRT', 'XME', 'XOP', 'IBB', 'KBE', 'ITB'], 'n': 200, 'target': 'QLD', 'safe': 'IEF'}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = []
