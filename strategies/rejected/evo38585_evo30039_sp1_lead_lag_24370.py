"""Backlog idea #38585 (blend). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY With the kelly overlay (categories 463-489) | sprint 1 (pairs_stat_arb) variation: SHY -> TLT; TLT -> IEF | mutation: blend with sp1_ibs_reversion_19920 (equal weight) | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 38585
    family = "blend"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY With the kelly overlay (categories 463-489) | sprint 1 (pairs_stat_arb) variation: SHY -> TLT; TLT -> IEF | mutation: blend with sp1_ibs_reversion_19920 (equal weight) | mutation: add overlay (only while SPY is above its 200-day)."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "SHY", "TLT", "IEF", "XLK", "SPY"]
    trade_symbols = ["QQQ", "IEF", "XLK"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'TLT', 'IEF'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ibs_reversion', 'symbols': ['XLK'], 'params': {'entry': 0.15, 'exit': 0.875, 'max_hold': 5, 'trend': 0}, 'overlays': ['vol_target'], 'trade_symbols': None}], 'risk_parity': False}
    overlays = ['market_trend']
