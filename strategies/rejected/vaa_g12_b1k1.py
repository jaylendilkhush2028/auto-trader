"""Backlog idea #226 (vigilant_aa). Generated from research/backlog.jsonl.

Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on .
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 226
    family = "vigilant_aa"
    description = "Keller VAA: hold the top 1 risky asset(s) by 13612W momentum only if fewer than 1 risky asset(s) are negative, else the best defensive bond ETF on ."
    source = "Keller & Keuning, 'Breadth Momentum and Vigilant Asset Allocation' (SSRN 2017) https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3002624"
    symbols = ["SPY", "QQQ", "IWM", "EFA", "EEM", "VNQ", "DBC", "GLD", "TLT", "IEF", "LQD", "HYG", "SHY"]
    trade_symbols = []
    params = {'risky': ['SPY', 'QQQ', 'IWM', 'EFA', 'EEM', 'VNQ', 'DBC', 'GLD', 'TLT', 'IEF', 'LQD', 'HYG'], 'safe': ['LQD', 'IEF', 'SHY'], 'top_k': 1, 'breadth': 1}
    overlays = []
