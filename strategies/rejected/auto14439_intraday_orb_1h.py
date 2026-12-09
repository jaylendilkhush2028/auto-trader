"""Backlog idea #14439 (intraday_orb, 1h bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. XLF on 30m bars, settings {'range_minutes': 60, 'stop': True} | variation: range_minutes 60 -> 90; 30m -> 1h bars.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14439
    rule = 'orb'
    symbols = ['XLF']
    timeframe = '1h'
    flat_overnight = True
    params = {'range_minutes': 90, 'stop': True}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. XLF on 30m bars, settings {'range_minutes': 60, 'stop': True} | variation: range_minutes 60 -> 90; 30m -> 1h bars."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
