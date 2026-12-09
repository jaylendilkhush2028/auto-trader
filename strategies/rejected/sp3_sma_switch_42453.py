"""Backlog idea #42453 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 3 (trend_following) variation: GLD -> SHY; drop overlay vol_target.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42453
    family = "sma_switch"
    description = "sma_switch | sprint 3 (trend_following) variation: GLD -> SHY; drop overlay vol_target."
    source = "Sprint 3 variation of tested idea lap_73a8daa981c0_sma_switch (rule: sma_switch)"
    symbols = ["SPY", "TQQQ", "GLD", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'on': 'SPY', 'n': 105, 'risk_on': ['TQQQ'], 'risk_off': ['SHY']}
    overlays = []
