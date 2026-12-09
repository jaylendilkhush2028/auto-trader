"""Backlog idea #4051 (xs_riskadj_momentum). Generated from research/backlog.jsonl.

Hold the top 2 of 10 industry ETFs by 126-day return / volatility if positive
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4051
    family = "xs_riskadj_momentum"
    description = "Hold the top 2 of 10 industry ETFs by 126-day return / volatility if positive"
    source = "Barroso & Santa-Clara, 'Momentum has its moments' (JFE 2015); risk-adjusted ranking https://doi.org/10.1016/j.jfineco.2014.11.010"
    symbols = ["SMH", "XBI", "KRE", "XHB", "XRT", "XME", "XOP", "IBB", "KBE", "ITB"]
    trade_symbols = []
    params = {'n': 126, 'top_k': 2, 'freq': 'W'}
    overlays = []
