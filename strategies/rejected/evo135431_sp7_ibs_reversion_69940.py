"""Backlog idea #135431 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 7 (mean_reversion) variation: add overlay market_trend; exit 0.8 -> 0.99 | mutation: add overlay (sized to 10% target volatility).
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135431
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 7 (mean_reversion) variation: add overlay market_trend; exit 0.8 -> 0.99 | mutation: add overlay (sized to 10% target volatility)."
    source = "Sprint 7 variation of tested idea lap_c976c8f2868c_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'entry': 0.1, 'exit': 0.99, 'max_hold': 5, 'trend': 0}
    overlays = ['crash_vol', 'market_trend', 'vol_target']
