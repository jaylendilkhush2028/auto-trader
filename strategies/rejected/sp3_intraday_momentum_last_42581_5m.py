"""Backlog idea #42581 (intraday_momentum_last, 5m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. GLD on 15m bars, settings {'first_minutes': 30, 'hold_minutes': 60, 'min_move': 0.0} | sprint 3 (trend_following) variation: GLD -> SPY; 15m -> 5m bars; first_minutes 30 -> 45.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 42581
    rule = 'momentum_last'
    symbols = ['SPY']
    timeframe = '5m'
    flat_overnight = True
    params = {'first_minutes': 45, 'hold_minutes': 480, 'min_move': 0.0}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. GLD on 15m bars, settings {'first_minutes': 30, 'hold_minutes': 60, 'min_move': 0.0} | sprint 3 (trend_following) variation: GLD -> SPY; 15m -> 5m bars; first_minutes 30 -> 45."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
