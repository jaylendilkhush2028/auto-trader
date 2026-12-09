"""Backlog idea #62470 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 6 (trend_following) variation: XLK -> TQQQ; GLD -> SHY; drop overlay vol_target.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 62470
    family = "sma_switch"
    description = "sma_switch | sprint 6 (trend_following) variation: XLK -> TQQQ; GLD -> SHY; drop overlay vol_target."
    source = "Sprint 6 variation of tested idea lap_bdb79ac0de44_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "XLK", "GLD", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'QQQ', 'n': 160, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
