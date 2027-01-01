"""Backlog idea #376435 (correlation_regime). Generated from research/backlog.jsonl.

Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | slight adjustment: lookback 504 -> 403; + market trend exit.
Why it might work: high average correlation means diversification is breaking down and predicts weak, volatile markets.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 376435
    family = "correlation_regime"
    description = "Step out of stocks when the sectors start moving in lockstep (average pairwise correlation high versus its own history), back in when they decouple | slight adjustment: lookback 504 -> 403; + market trend exit."
    source = "Pollet & Wilson, 'Average correlation and stock market returns' (J. Financial Economics 2010) https://doi.org/10.1016/j.jfineco.2009.12.004"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "QQQ", "QLD"]
    trade_symbols = ["QLD"]
    params = {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'QLD', 'risk_off': 'cash', 'n': 15, 'lookback': 403, 'q': 0.7, 'trend': 150, 'freq': 'D'}
    overlays = ['market_trend']
