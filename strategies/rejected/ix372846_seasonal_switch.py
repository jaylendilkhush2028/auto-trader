"""Backlog idea #372846 (seasonal_switch). Generated from research/backlog.jsonl.

seasonal_switch | slight adjustment: + atr filter exit.
Why it might work: a nearby setting of a calendar seasonal rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372846
    family = "seasonal_switch"
    description = "seasonal_switch | slight adjustment: + atr filter exit."
    source = "Sprint 3 variation of tested idea lap_4852524613b4_seasonal_switch (rule: seasonal_switch)"
    symbols = ["QQQ", "IEF", "SHY", "TLT"]
    trade_symbols = []
    params = {'risky': ['QQQ'], 'safe': ['TLT'], 'months': [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12]}
    overlays = ['vol_target', 'atr_filter']
