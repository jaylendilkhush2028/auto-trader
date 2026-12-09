"""Backlog idea #42179 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 3 (trend_following) variation: QQQ -> QLD; SHY -> TLT; TLT -> GLD.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42179
    family = "sma_switch"
    description = "sma_switch | sprint 3 (trend_following) variation: QQQ -> QLD; SHY -> TLT; TLT -> GLD."
    source = "Sprint 3 variation of tested idea lap_048d53d25845_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "GLD", "SHY", "QLD", "TLT"]
    trade_symbols = ["QLD", "GLD"]
    params = {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = []
