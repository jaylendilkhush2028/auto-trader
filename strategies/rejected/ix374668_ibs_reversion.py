"""Backlog idea #374668 (ibs_reversion). Generated from research/backlog.jsonl.

ibs_reversion | slight adjustment: market SSO -> QQQ; + vol target exit.
Why it might work: a nearby setting of a mean reversion rule that came close to passing.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374668
    family = "ibs_reversion"
    description = "ibs_reversion | slight adjustment: market SSO -> QQQ; + vol target exit."
    source = "Sprint 22 variation of tested idea lap_5754470a6017_ibs_reversion (rule: ibs_reversion)"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'entry': 0.16, 'exit': 0.99, 'max_hold': 4, 'trend': 0}
    overlays = ['time_exit', 'vol_target']
