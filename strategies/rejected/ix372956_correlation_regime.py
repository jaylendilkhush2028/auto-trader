"""Backlog idea #372956 (correlation_regime). Generated from research/backlog.jsonl.

Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | slight adjustment: freq W -> D.
Why it might work: high average correlation means diversification is breaking down and predicts weak, volatile markets.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372956
    family = "correlation_regime"
    description = "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | slight adjustment: freq W -> D."
    source = "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010) https://doi.org/10.1016/j.jfineco.2009.12.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY"]
    trade_symbols = ["SPY"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'cash', 'n': 15, 'lookback': 252, 'q': 0.7, 'trend': 400, 'freq': 'D'}
    overlays = []
