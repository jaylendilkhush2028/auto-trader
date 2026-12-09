"""Backlog idea #30956 (intraday_momentum_last, 5m bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. TLT on 15m bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.002} | variation: first_minutes 42 -> 21; 15m -> 1m bars; 1m -> 5m bars.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 30956
    rule = 'momentum_last'
    symbols = ['TLT']
    timeframe = '5m'
    flat_overnight = True
    params = {'first_minutes': 21, 'hold_minutes': 60, 'min_move': 0.0016}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. TLT on 15m bars, settings {'first_minutes': 60, 'hold_minutes': 60, 'min_move': 0.002} | variation: first_minutes 42 -> 21; 15m -> 1m bars; 1m -> 5m bars."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
