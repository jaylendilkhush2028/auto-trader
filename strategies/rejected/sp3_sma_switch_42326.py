"""Backlog idea #42326 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 3 (trend_following) variation: drop overlay vol_target; n 240 -> 168.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42326
    family = "sma_switch"
    description = "sma_switch | sprint 3 (trend_following) variation: drop overlay vol_target; n 240 -> 168."
    source = "Sprint 3 variation of tested idea lap_2c5532b00222_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "QLD", "GLD"]
    trade_symbols = ["QLD", "GLD"]
    params = {'on': 'QQQ', 'n': 168, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = []
