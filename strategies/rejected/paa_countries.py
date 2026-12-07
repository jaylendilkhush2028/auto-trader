"""Backlog idea #264 (protective_aa). Generated from research/backlog.jsonl.

Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 264
    family = "protective_aa"
    description = "Keller PAA: top 6 trending assets, with a bond share that grows as more assets fall below their 12-month average on 18 country ETFs."
    source = "Keller & Keuning, 'Protective Asset Allocation' (SSRN 2016) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=2759734"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['EWJ', 'EWG', 'EWU', 'EWC', 'EWA', 'EWH', 'EWS', 'EWT', 'EWY', 'EWZ', 'EWW', 'EWL', 'EWP', 'EWQ', 'EWI', 'EWN', 'EWD', 'FXI'], 'safe': ['IEF'], 'top_k': 6}
    overlays = []
