"""Backlog idea #511261 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: sp24_sma_switch_495808; sp10_ibs_reversion_115959; g_lead_xly_20_sso_shy | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 511261
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: sp24_sma_switch_495808; sp10_ibs_reversion_115959; g_lead_xly_20_sso_shy | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["QQQ", "QLD", "SHY", "SPY", "TQQQ", "XLY", "SSO"]
    trade_symbols = ["QQQ", "SHY", "TQQQ", "SSO"]
    params = {'parts': [{'family': 'sma_switch', 'symbols': ['QQQ', 'QLD', 'SHY', 'SPY'], 'params': {'on': 'QQQ', 'n': 600, 'risk_on': ['QQQ'], 'risk_off': ['SHY']}, 'overlays': ['crash_vol'], 'trade_symbols': ['QQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.144, 'exit': 0.875, 'max_hold': 10, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'lead_lag', 'symbols': ['XLY', 'SSO', 'SHY'], 'params': {'leader': 'XLY', 'n': 20, 'risk_on': ['SSO'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': [], 'trade_symbols': ['SSO', 'SHY']}], 'risk_parity': False}
    overlays = ['crash_vol']
