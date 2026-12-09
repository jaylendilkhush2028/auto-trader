"""Backlog idea #16551 (intraday_ib_breakout, 15m bars). Generated from research/backlog.jsonl.

Initial balance: trade a break of the first hour's range (or fade a failed break), flat at the close. IWM on 15m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 16551
    rule = 'ib_breakout'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {}
    description = "Initial balance: trade a break of the first hour's range (or fade a failed break), flat at the close. IWM on 15m bars, settings as published."
    source = "Dalton, Jones & Dalton, 'Mind Over Markets' (initial balance and range extension) https://www.marketcalls.in/market-profile/market-profile-how-to-play-80-percentage-rule.html"
