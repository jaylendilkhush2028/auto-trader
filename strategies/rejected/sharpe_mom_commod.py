"""Backlog idea #661 (xs_riskadj_momentum). Generated from research/backlog.jsonl.

Hold the top 2 by 6-month return / volatility if positive, monthly on 6 commodity ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 661
    family = "xs_riskadj_momentum"
    description = "Hold the top 2 by 6-month return / volatility if positive, monthly on 6 commodity ETFs."
    source = "Barroso & Santa-Clara, 'Momentum has its moments' (JFE 2015); risk-adjusted ranking https://doi.org/10.1016/j.jfineco.2014.11.010"
    symbols = ["GLD", "SLV", "DBC", "USO", "DBA", "GDX"]
    trade_symbols = []
    params = {'top_k': 2}
    overlays = []
