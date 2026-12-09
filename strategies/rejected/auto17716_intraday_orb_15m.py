"""Backlog idea #17716 (intraday_orb, 15m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. GLD on 15m bars, settings {'range_minutes': 30, 'stop': True} | variation: range_minutes 30 -> 24; range_minutes 24 -> 12; range_minutes 12 -> 18.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17716
    rule = 'orb'
    symbols = ['GLD']
    timeframe = '15m'
    flat_overnight = True
    params = {'range_minutes': 18, 'stop': True}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. GLD on 15m bars, settings {'range_minutes': 30, 'stop': True} | variation: range_minutes 30 -> 24; range_minutes 24 -> 12; range_minutes 12 -> 18."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
