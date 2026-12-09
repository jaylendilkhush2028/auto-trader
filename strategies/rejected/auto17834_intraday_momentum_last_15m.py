"""Backlog idea #17834 (intraday_momentum_last, 15m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. IWM on 15m bars, settings {'first_minutes': 30, 'hold_minutes': 30, 'min_move': 0.0} | variation: first_minutes 30 -> 24; first_minutes 24 -> 36; first_minutes 36 -> 29.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17834
    rule = 'momentum_last'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'first_minutes': 29, 'hold_minutes': 30, 'min_move': 0.0}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. IWM on 15m bars, settings {'first_minutes': 30, 'hold_minutes': 30, 'min_move': 0.0} | variation: first_minutes 30 -> 24; first_minutes 24 -> 36; first_minutes 36 -> 29."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
