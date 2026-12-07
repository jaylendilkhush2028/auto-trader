"""Backlog idea #540 (xs_13612w). Generated from research/backlog.jsonl.

Hold the top 3 by Keller's 13612W momentum if positive, monthly on 8 bond ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 540
    family = "xs_13612w"
    description = "Hold the top 3 by Keller's 13612W momentum if positive, monthly on 8 bond ETFs."
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = []
