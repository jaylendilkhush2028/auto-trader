"""Backlog idea #42458 (sma_switch). Generated from research/backlog.jsonl.

sma_switch | sprint 3 (trend_following) variation: drop overlay vol_target; add overlay market_trend.
Why it might work: a nearby setting of a trend following rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 42458
    family = "sma_switch"
    description = "sma_switch | sprint 3 (trend_following) variation: drop overlay vol_target; add overlay market_trend."
    source = "Sprint 3 variation of tested idea lap_67d64c3648fd_sma_switch (rule: sma_switch)"
    symbols = ["QQQ", "QLD", "SHY", "GLD", "SPY"]
    trade_symbols = ["QLD", "GLD"]
    params = {'on': 'QQQ', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['GLD']}
    overlays = ['market_trend']
