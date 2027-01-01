"""Backlog idea #428215 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix363988_correlation_regime; ix364030_lead_lag; ix362217_ibs_reversion; g_ratio_xhb_spy_50_qld_ief | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 428215
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix363988_correlation_regime; ix364030_lead_lag; ix362217_ibs_reversion; g_ratio_xhb_spy_50_qld_ief | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SSO", "TLT", "LQD", "QQQ", "SHY", "IEF", "SPY", "TQQQ", "XHB", "QLD"]
    trade_symbols = ["SSO", "TLT", "QQQ", "IEF", "TQQQ", "QLD"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SSO', 'TLT'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SSO', 'risk_off': 'TLT', 'n': 24, 'lookback': 126, 'q': 0.6, 'trend': 0, 'freq': 'W'}, 'overlays': ['atr_filter'], 'trade_symbols': ['SSO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'SHY', 'IEF', 'SPY'], 'params': {'leader': 'LQD', 'n': 139, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'atr_filter'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.16, 'exit': 0.84, 'max_hold': 5, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XHB', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'XHB', 'den': 'SPY', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}], 'risk_parity': True}
    overlays = ['market_trend']
