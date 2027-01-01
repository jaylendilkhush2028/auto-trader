"""Backlog idea #372897 (correlation_regime). Generated from research/backlog.jsonl.

Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | slight adjustment: lookback 88 -> 110.
Why it might work: high average correlation means diversification is breaking down and predicts weak, volatile markets.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 372897
    family = "correlation_regime"
    description = "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | slight adjustment: lookback 88 -> 110."
    source = "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010) https://doi.org/10.1016/j.jfineco.2009.12.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "TLT"]
    trade_symbols = ["SPY", "TLT"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'SPY', 'risk_off': 'TLT', 'n': 10, 'lookback': 110, 'q': 0.85, 'trend': 100, 'freq': 'D'}
    overlays = []
