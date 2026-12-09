"""Backlog idea #44932 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: XLK -> TQQQ; IEF -> TLT.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44932
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: XLK -> TQQQ; IEF -> TLT."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "IEF", "SPY", "TQQQ", "XLK", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}
    overlays = ['kelly']
