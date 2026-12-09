"""Backlog idea #14681 (intraday_orb, 30m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. IWM on 30m bars, settings {'range_minutes': 60, 'stop': False} | variation: 30m -> 1h bars; range_minutes 60 -> 75; 1h -> 30m bars.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14681
    rule = 'orb'
    symbols = ['IWM']
    timeframe = '30m'
    flat_overnight = True
    params = {'range_minutes': 75, 'stop': False}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. IWM on 30m bars, settings {'range_minutes': 60, 'stop': False} | variation: 30m -> 1h bars; range_minutes 60 -> 75; 1h -> 30m bars."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
