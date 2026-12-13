"""Backlog idea #300198 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_188374; g_lead_hyg_20_tqqq_shy; sp12_amihud_regime_146796 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 300198
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: sp16_ibs_reversion_188374; g_lead_hyg_20_tqqq_shy; sp12_amihud_regime_146796 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["TQQQ", "HYG", "SHY", "IWM", "UPRO", "TLT", "QQQ", "SPY"]
    trade_symbols = ["TQQQ", "SHY", "TLT"]
    params = {'parts': [{'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['HYG', 'TQQQ', 'SHY'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': True}
    overlays = ['crash_vol']
