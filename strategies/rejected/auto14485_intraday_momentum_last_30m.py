"""Backlog idea #14485 (intraday_momentum_last, 30m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. TLT on 1h bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.0} | variation: first_minutes 60 -> 48; TLT -> SMH; 1h -> 30m bars.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14485
    rule = 'momentum_last'
    symbols = ['SMH']
    timeframe = '30m'
    flat_overnight = True
    params = {'first_minutes': 48, 'hold_minutes': 60, 'min_move': 0.0}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. TLT on 1h bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.0} | variation: first_minutes 60 -> 48; TLT -> SMH; 1h -> 30m bars."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
