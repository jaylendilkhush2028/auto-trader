"""Backlog idea #17969 (intraday_orb, 5m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. IWM on 1m bars, settings {'range_minutes': 5, 'stop': False} | variation: range_minutes 5 -> 8; range_minutes 8 -> 4; 1m -> 5m bars.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17969
    rule = 'orb'
    symbols = ['IWM']
    timeframe = '5m'
    flat_overnight = True
    params = {'range_minutes': 4, 'stop': False}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. IWM on 1m bars, settings {'range_minutes': 5, 'stop': False} | variation: range_minutes 5 -> 8; range_minutes 8 -> 4; 1m -> 5m bars."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
