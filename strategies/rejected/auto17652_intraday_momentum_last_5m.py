"""Backlog idea #17652 (intraday_momentum_last, 5m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. QQQ on 5m bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.002} | variation: hold_minutes 60 -> 75; first_minutes 60 -> 120; hold_minutes 75 -> 150.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17652
    rule = 'momentum_last'
    symbols = ['QQQ']
    timeframe = '5m'
    flat_overnight = True
    params = {'first_minutes': 120, 'hold_minutes': 150, 'min_move': 0.002}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. QQQ on 5m bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.002} | variation: hold_minutes 60 -> 75; first_minutes 60 -> 120; hold_minutes 75 -> 150."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
