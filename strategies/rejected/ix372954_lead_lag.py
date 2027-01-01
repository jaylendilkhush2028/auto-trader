"""Backlog idea #372954 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | slight adjustment: n 40 -> 64; + chandelier exit.
Why it might work: how a position is sized and exited can matter as much as the entry signal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372954
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else IEF With the kelly overlay (categories 463-489) | slight adjustment: n 40 -> 64; + chandelier exit."
    source = "see the rule's docstring"
    symbols = ["HYG", "QQQ", "IEF", "SHY", "UPRO"]
    trade_symbols = ["UPRO", "SHY"]
    params = {'leader': 'HYG', 'n': 64, 'risk_on': ['UPRO'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['kelly', 'chandelier']
