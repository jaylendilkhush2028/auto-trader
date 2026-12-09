"""Backlog idea #17270 (intraday_hod_breakout, 30m bars). Generated from research/backlog.jsonl.

Session high/low breakout after 11:00: buy a new high of day, sell a new low, flat at the close. SPY on 30m bars, settings as published | variation: SPY -> TQQQ.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17270
    rule = 'hod_breakout'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {}
    description = 'Session high/low breakout after 11:00: buy a new high of day, sell a new low, flat at the close. SPY on 30m bars, settings as published | variation: SPY -> TQQQ.'
    source = 'Crabel (1990); Zarattini & Aziz intraday momentum work'
