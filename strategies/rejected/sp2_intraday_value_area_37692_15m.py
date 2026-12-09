"""Backlog idea #37692 (intraday_value_area, 15m bars). Generated from research/backlog.jsonl.

Market/Volume Profile value area: after an open outside yesterday's 70% value area, Dalton's 80% rule trades back through value once price is accepted inside; the acceptance variant trades away from value. QQQ on 15m bars, settings {'kind': 'volume'} | sprint 2 (price_action_smc) variation: QQQ -> UPRO.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 37692
    rule = 'value_area'
    symbols = ['UPRO']
    timeframe = '15m'
    flat_overnight = True
    params = {'kind': 'volume'}
    description = "Market/Volume Profile value area: after an open outside yesterday's 70% value area, Dalton's 80% rule trades back through value once price is accepted inside; the acceptance variant trades away from value. QQQ on 15m bars, settings {'kind': 'volume'} | sprint 2 (price_action_smc) variation: QQQ -> UPRO."
    source = "Dalton, Jones & Dalton, 'Mind Over Markets' (1990/2013); Steidlmayer Market Profile (CBOT 1984) https://www.marketcalls.in/market-profile/market-profile-how-to-play-80-percentage-rule.html"
