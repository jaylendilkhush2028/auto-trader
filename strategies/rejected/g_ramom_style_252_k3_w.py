"""Backlog idea #4924 (xs_riskadj_momentum). Generated from research/backlog.jsonl.

Hold the top 3 of US style ETFs (value/growth/size) by 252-day return / volatility if positive
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 4924
    family = "xs_riskadj_momentum"
    description = "Hold the top 3 of US style ETFs (value/growth/size) by 252-day return / volatility if positive"
    source = "Barroso & Santa-Clara, 'Momentum has its moments' (JFE 2015); risk-adjusted ranking https://doi.org/10.1016/j.jfineco.2014.11.010"
    symbols = ["IWD", "IWF", "IWN", "IWO", "MDY", "SPY"]
    trade_symbols = []
    params = {'n': 252, 'top_k': 3, 'freq': 'W'}
    overlays = []
