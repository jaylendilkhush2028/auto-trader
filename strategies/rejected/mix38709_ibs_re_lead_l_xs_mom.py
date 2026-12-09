"""Backlog idea #38709 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_ibs_smh_0p3_0p8_10_0; sp1_lead_lag_23270; g_mom_growth_126_21_k1_w.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38709
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_ibs_smh_0p3_0p8_10_0; sp1_lead_lag_23270; g_mom_growth_126_21_k1_w."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "LQD", "QQQ", "TLT", "SHY", "UPRO", "QLD", "XLK", "XLY", "XLV", "IWM"]
    trade_symbols = ["SMH", "QLD", "SHY", "QQQ", "XLK", "XLY", "XLV", "IWM"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['SMH'], 'params': {'entry': 0.3, 'exit': 0.8, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'UPRO', 'QLD'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['QLD', 'SHY']}, {'family': 'xs_momentum', 'symbols': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'params': {'n': 126, 'skip': 21, 'top_k': 1, 'freq': 'W', 'abs_filter': False}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = []
