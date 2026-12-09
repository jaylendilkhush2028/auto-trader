"""Backlog idea #57375 (correlation_regime). Generated from research/backlog.jsonl.

Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | variation: add overlay market_trend; q 0.8 -> 0.99; drop overlay market_trend.
Why it might work: high average correlation means diversification is breaking down and predicts weak, volatile markets.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 57375
    family = "correlation_regime"
    description = "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | variation: add overlay market_trend; q 0.8 -> 0.99; drop overlay market_trend."
    source = "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010) https://doi.org/10.1016/j.jfineco.2009.12.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SPY", "IEF", "SHY", "TQQQ", "GLD"]
    trade_symbols = ["TQQQ", "GLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 7, 'lookback': 126, 'q': 0.99, 'trend': 200, 'freq': 'W'}
    overlays = []
