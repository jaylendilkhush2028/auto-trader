"""Backlog idea #16536 (intraday_hod_breakout, 15m bars). Generated from research/backlog.jsonl.

Session high/low breakout after 11:00: buy a new high of day, sell a new low, flat at the close. QQQ on 15m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16536
    rule = 'hod_breakout'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {}
    description = 'Session high/low breakout after 11:00: buy a new high of day, sell a new low, flat at the close. QQQ on 15m bars, settings as published.'
    source = 'Crabel (1990); Zarattini & Aziz intraday momentum work'
