"""Backlog idea #216356 (trend_and_vol). Generated from research/backlog.jsonl.

trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; GLD -> TLT; TLT -> GLD.
Why it might work: a nearby setting of a tactical allocation rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 216356
    family = "trend_and_vol"
    description = "trend_and_vol | sprint 18 (tactical_allocation) variation: add overlay vol_target; GLD -> TLT; TLT -> GLD."
    source = "Sprint 18 variation of tested idea lap_ad7df1e73a51_trend_and_vol (rule: trend_and_vol)"
    symbols = ["QQQ", "GLD", "SPY", "TLT"]
    trade_symbols = ["QQQ", "GLD"]
    params = {'on': 'QQQ', 'trend': 200, 'n': 40, 'risk_on': ['QQQ'], 'risk_off': ['GLD']}
    overlays = ['crash_vol', 'vol_target']
