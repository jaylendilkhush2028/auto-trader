"""Backlog idea #514925 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.7 -> 0.49; XLK -> TQQQ; exit 0.49 -> 0.735.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514925
    family = "ibs_reversion"
    description = "ibs_reversion | sprint 25 (mean_reversion) variation: exit 0.7 -> 0.49; XLK -> TQQQ; exit 0.49 -> 0.735."
    source = "Sprint 25 variation of tested idea lap_df8cc86191a4_ibs_reversion (rule: ibs_reversion)"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.735, 'max_hold': 10, 'trend': 0}
    overlays = ['crash_vol']
