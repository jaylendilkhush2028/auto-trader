"""Backlog idea #44886 (lead_lag). Generated from research/backlog.jsonl.

Hold XLK when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: XLK -> UPRO; UPRO -> QQQ; QQQ -> QLD.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44886
    family = "lead_lag"
    description = "Hold XLK when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | sprint 4 (pairs_stat_arb) variation: XLK -> UPRO; UPRO -> QQQ; QQQ -> QLD."
    source = "see the rule's docstring"
    symbols = ["HYG", "XLK", "IEF", "UPRO", "QQQ", "QLD"]
    trade_symbols = ["QLD", "IEF"]
    params = {'leader': 'HYG', 'n': 40, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['kelly']
