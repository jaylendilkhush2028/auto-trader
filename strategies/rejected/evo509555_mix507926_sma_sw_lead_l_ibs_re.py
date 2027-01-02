"""Backlog idea #509555 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_sma_switch_495558; g_lead_hyg_20_upro_ief; ix481785_ibs_reversion | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 509555
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_sma_switch_495558; g_lead_hyg_20_upro_ief; ix481785_ibs_reversion | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "TLT", "SHY", "SPY", "HYG", "UPRO", "IEF", "TQQQ"]
    trade_symbols = ["QQQ", "SHY", "UPRO", "IEF", "TQQQ"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'TLT', 'SHY', 'SPY'], 'params': {'on': 'QQQ', 'n': 225, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'lead_lag', 'symbols': ['HYG', 'UPRO', 'IEF'], 'params': {'leader': 'HYG', 'n': 20, 'risk_on': ['UPRO'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': [], 'trade_symbols': ['UPRO', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': ['chandelier'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['crash_vol']
