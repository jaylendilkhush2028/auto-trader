"""Backlog idea #514852 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> SMH; entry 0.25 -> 0.312; SMH -> TQQQ.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514852
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: XLK -> SMH; entry 0.25 -> 0.312; SMH -> TQQQ."
    source = "Sprint 25 variation of tested idea lap_919367cc9234_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.312, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = []
