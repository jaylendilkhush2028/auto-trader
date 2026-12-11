"""Backlog idea #144968 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 12 (trend_following) variation: drop overlay vol_target; drop overlay market_trend.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 144968
    family = "sma_switch"
    description = "sma_switch | sprint 12 (trend_following) variation: drop overlay vol_target; drop overlay market_trend."
    source = "Sprint 12 variation of tested idea lap_5b95132691c0_sma_switch (rule: sma_switch)"
    symbols = ["SPY", "TQQQ", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'on': 'SPY', 'n': 100, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}
    overlays = []
