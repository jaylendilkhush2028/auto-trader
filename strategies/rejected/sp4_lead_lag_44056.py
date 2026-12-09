"""Backlog idea #44890 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: IEF -> GLD; QQQ -> SSO; SSO -> TQQQ.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44890
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: IEF -> GLD; QQQ -> SSO; SSO -> TQQQ."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "IEF", "GLD", "SSO", "TQQQ"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'leader': 'HYG', 'n': 42, 'risk_on': ['TQQQ'], 'risk_off': ['GLD'], 'invert': False}
    overlays = ['kelly']
