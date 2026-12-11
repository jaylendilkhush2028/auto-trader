"""Backlog idea #138138 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_20_upro_ief; sp7_ibs_reversion_70421; sp6_amihud_regime_66942 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 138138
    family = "blend"
    description = "Random equal-risk blend of 3 market-beating ideas: g_lead_hyg_20_upro_ief; sp7_ibs_reversion_70421; sp6_amihud_regime_66942 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "UPRO", "IEF", "QLD", "SPY", "TQQQ", "SHY"]
    trade_symbols = ["UPRO", "IEF", "QLD", "TQQQ", "SHY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['QLD', 'SPY'], 'params': {'entry': 0.098, 'exit': 0.8, 'max_hold': 20, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}, {'family': 'amihud_regime', 'symbols': ['SPY', 'TQQQ', 'SHY'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 44, 'lookback': 252, 'q': 0.3, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 4}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}], 'risk_parity': True}
    overlays = ['crash_vol']
