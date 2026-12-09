"""Backlog idea #11494 (intraday_momentum_last, 30m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. DIA on 30m bars, settings {'first_minutes': 60, 'hold_minutes': 30, 'min_move': 0.002}.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 11494
    rule = 'momentum_last'
    symbols = ['DIA']
    timeframe = '30m'
    flat_overnight = True
    params = {'first_minutes': 60, 'hold_minutes': 30, 'min_move': 0.002}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. DIA on 30m bars, settings {'first_minutes': 60, 'hold_minutes': 30, 'min_move': 0.002}."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
