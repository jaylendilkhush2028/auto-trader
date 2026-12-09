"""Backlog idea #13143 (intraday_power_of_three, 15m bars). Generated from research/backlog.jsonl.

ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close back inside = entry toward the other side (distribution), flat at the close. QQQ on 15m bars, settings as published.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13143
    rule = 'power_of_three'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {}
    description = 'ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close back inside = entry toward the other side (distribution), flat at the close. QQQ on 15m bars, settings as published.'
    source = "ICT (Michael Huddleston) public mentorship material; mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
