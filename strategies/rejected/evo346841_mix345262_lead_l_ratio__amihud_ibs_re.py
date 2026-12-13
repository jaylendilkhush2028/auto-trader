"""Backlog idea #346841 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp16_lead_lag_189570; g_ratio_smh_spy_50_upro_ief; sp12_amihud_regime_146796; sp16_ibs_reversion_188374 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 346841
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp16_lead_lag_189570; g_ratio_smh_spy_50_upro_ief; sp12_amihud_regime_146796; sp16_ibs_reversion_188374 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "IEF", "DIA", "TQQQ", "SMH", "UPRO", "IWM", "TLT", "QQQ"]
    trade_symbols = ["TQQQ", "IEF", "UPRO", "TLT"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'IEF', 'DIA', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'UPRO', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 50, 'risk_on': ['UPRO'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 21, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 250, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.12, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}], 'risk_parity': True}
    overlays = ['crash_vol']
