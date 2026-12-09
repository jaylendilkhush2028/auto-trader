"""Backlog idea #3804 (vigilant_aa). Generated from research/backlog.jsonl.

Keller VAA: top 3 of QQQ/XLK/SMH/XLY/XLV/IWM by 13612W unless 3+ are negative, then the best of LQD/IEF/SHY
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3804
    family = "vigilant_aa"
    description = "Keller VAA: top 3 of QQQ/XLK/SMH/XLY/XLV/IWM by 13612W unless 3+ are negative, then the best of LQD/IEF/SHY"
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["QQQ", "XLK", "SMH", "XLY", "XLV", "IWM", "LQD", "IEF", "SHY"]
    trade_symbols = []
    params = {'risky': ['QQQ', 'XLK', 'SMH', 'XLY', 'XLV', 'IWM'], 'safe': ['LQD', 'IEF', 'SHY'], 'top_k': 3, 'breadth': 3}
    overlays = []
