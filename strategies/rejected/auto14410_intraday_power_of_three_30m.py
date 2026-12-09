"""Backlog idea #14410 (intraday_power_of_three, 30m bars). Generated from research/backlog.jsonl.

ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close back inside = entry toward the other side (distribution), flat at the close. IWM on 30m bars, settings {'range_minutes': 30} | variation: IWM -> QLD; range_minutes 30 -> 21; QLD -> GLD.
Why it might work: the open absorbs overnight orders and stop runs; once that settles, the day's direction tends to persist.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14410
    rule = 'power_of_three'
    symbols = ['GLD']
    timeframe = '30m'
    flat_overnight = True
    params = {'range_minutes': 21}
    description = "ICT Power of Three (AMD): opening range = accumulation, a push beyond it = manipulation, a close back inside = entry toward the other side (distribution), flat at the close. IWM on 30m bars, settings {'range_minutes': 30} | variation: IWM -> QLD; range_minutes 30 -> 21; QLD -> GLD."
    source = "ICT (Michael Huddleston) public mentorship material; mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
