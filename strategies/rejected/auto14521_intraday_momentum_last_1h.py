"""Backlog idea #14521 (intraday_momentum_last, 1h bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. IWM on 1h bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.002} | variation: min_move 0.002 -> 0.004; IWM -> GLD; first_minutes 60 -> 42.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14521
    rule = 'momentum_last'
    symbols = ['GLD']
    timeframe = '1h'
    flat_overnight = True
    params = {'first_minutes': 42, 'hold_minutes': 60, 'min_move': 0.004}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. IWM on 1h bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.002} | variation: min_move 0.002 -> 0.004; IWM -> GLD; first_minutes 60 -> 42."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
