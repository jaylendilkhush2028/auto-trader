"""Backlog idea #46678 (intraday_momentum_last, 1m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. GLD on 15m bars, settings {'first_minutes': 30, 'hold_minutes': 60, 'min_move': 0.0} | variation: 1m -> 15m bars; 15m -> 1m bars; XLK -> TQQQ.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46678
    rule = 'momentum_last'
    symbols = ['TQQQ']
    timeframe = '1m'
    flat_overnight = True
    params = {'first_minutes': 45, 'hold_minutes': 480, 'min_move': 0.0}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. GLD on 15m bars, settings {'first_minutes': 30, 'hold_minutes': 60, 'min_move': 0.0} | variation: 1m -> 15m bars; 15m -> 1m bars; XLK -> TQQQ."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
