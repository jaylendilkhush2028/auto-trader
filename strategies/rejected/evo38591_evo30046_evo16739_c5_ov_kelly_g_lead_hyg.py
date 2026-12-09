"""Backlog idea #38591 (blend). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | mutation: add overlay (half size in high-volatility markets) | mutation: blend with sp1_ibs_reversion_19920 (equal weight) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38591
    family = "blend"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | mutation: add overlay (half size in high-volatility markets) | mutation: blend with sp1_ibs_reversion_19920 (equal weight) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "XLK"]
    trade_symbols = ["QQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly', 'crash_vol'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
