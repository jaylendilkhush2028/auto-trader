"""Backlog idea #309 (xs_riskadj_momentum). Generated from research/backlog.jsonl.

Hold the top 3 by 6-month return / volatility if positive, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 309
    family = "xs_riskadj_momentum"
    description = "Hold the top 3 by 6-month return / volatility if positive, monthly (only while SPY is above its 200-day) on the 9 SPDR sectors."
    source = "Barroso & Santa-Clara, 'Momentum has its moments' (JFE 2015); risk-adjusted ranking https://doi.org/10.1016/j.jfineco.2014.11.010"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    params = {}
    overlays = ['market_trend']
