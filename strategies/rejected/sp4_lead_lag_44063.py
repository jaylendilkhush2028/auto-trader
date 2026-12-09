"""Backlog idea #44897 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: QQQ -> TQQQ; drop overlay market_trend.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44897
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: QQQ -> TQQQ; drop overlay market_trend."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "SHY", "TLT", "IEF", "SPY", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['kelly']
