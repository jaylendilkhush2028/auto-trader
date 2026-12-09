"""Backlog idea #17655 (intraday_orb, 5m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. XLF on 15m bars, settings {'range_minutes': 30, 'stop': True} | variation: range_minutes 30 -> 60; 15m -> 5m bars; range_minutes 60 -> 48.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17655
    rule = 'orb'
    symbols = ['XLF']
    timeframe = '5m'
    flat_overnight = True
    params = {'range_minutes': 48, 'stop': True}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. XLF on 15m bars, settings {'range_minutes': 30, 'stop': True} | variation: range_minutes 30 -> 60; 15m -> 5m bars; range_minutes 60 -> 48."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
