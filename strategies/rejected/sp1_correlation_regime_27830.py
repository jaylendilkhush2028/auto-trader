"""Backlog idea #27830 (correlation_regime). Generated from research/backlog.jsonl.

Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | sprint 1 new category: risk_on=TQQQ, risk_off=TLT, n=30, lookback=504, q=0.75, trend=150, freq=W.
Why it might work: high average correlation means diversification is breaking down and predicts weak, volatile markets.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 27830
    family = "correlation_regime"
    description = "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | sprint 1 new category: risk_on=TQQQ, risk_off=TLT, n=30, lookback=504, q=0.75, trend=150, freq=W."
    source = "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010) https://doi.org/10.1016/j.jfineco.2009.12.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "TQQQ", "TLT"]
    trade_symbols = ["TQQQ", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 30, 'lookback': 504, 'q': 0.75, 'trend': 150, 'freq': 'W'}
    overlays = []
