"""Backlog idea #14916 (intraday_momentum_last, 1h bars). Generated from research/backlog.jsonl.

Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. UPRO on 30m bars, settings {'first_minutes': 30, 'hold_minutes': 30, 'min_move': 0.002} | variation: 30m -> 1h bars; UPRO -> SSO; SSO -> XLK.
Why it might work: dealers hedging short gamma and late-informed traders push the last half hour in the direction of the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14916
    rule = 'momentum_last'
    symbols = ['XLK']
    timeframe = '1h'
    flat_overnight = True
    params = {'first_minutes': 30, 'hold_minutes': 30, 'min_move': 0.002}
    description = "Market intraday momentum: the first interval's move (from yesterday's close) sets the direction for the final interval; flat at the close. UPRO on 30m bars, settings {'first_minutes': 30, 'hold_minutes': 30, 'min_move': 0.002} | variation: 30m -> 1h bars; UPRO -> SSO; SSO -> XLK."
    source = "Gao, Han, Li & Zhou, 'Market Intraday Momentum', JFE 2018; Baltussen, Da, Lammers & Martens, 'Hedging demand and market intraday momentum', JFE 2021 (16 markets, dealer gamma hedging) https://www3.nd.edu/~zda/intramom.pdf"
