"""Backlog idea #14436 (intraday_power_of_three, 1h bars). Generated from research/backlog.jsonl.

ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close back inside = entry toward the other side (distribution), flat at the close. QQQ on 30m bars, settings {'range_minutes': 30} | variation: 30m -> 1h bars.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14436
    rule = 'power_of_three'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = True
    params = {'range_minutes': 30}
    description = "ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close back inside = entry toward the other side (distribution), flat at the close. QQQ on 30m bars, settings {'range_minutes': 30} | variation: 30m -> 1h bars."
    source = "ICT (Michael Huddleston) public mentorship material; mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
