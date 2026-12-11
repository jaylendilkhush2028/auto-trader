"""Backlog idea #145040 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 12 (trend_following) variation: SHY -> IEF; QQQ -> TQQQ.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 145040
    family = "sma_switch"
    description = "sma_switch | sprint 12 (trend_following) variation: SHY -> IEF; QQQ -> TQQQ."
    source = "Sprint 12 variation of tested idea lap_ca329fb80494_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "SSO", "SHY", "IEF", "TQQQ"]
    trade_symbols = ["TQQQ", "IEF"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['IEF']}
    overlays = []
