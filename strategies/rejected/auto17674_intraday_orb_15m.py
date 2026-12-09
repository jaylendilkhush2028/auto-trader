"""Backlog idea #17674 (intraday_orb, 15m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. IWM on 5m bars, settings {'range_minutes': 5, 'stop': False} | variation: 5m -> 15m bars; 15m -> 1m bars; 1m -> 15m bars.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17674
    rule = 'orb'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'range_minutes': 5, 'stop': False}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. IWM on 5m bars, settings {'range_minutes': 5, 'stop': False} | variation: 5m -> 15m bars; 15m -> 1m bars; 1m -> 15m bars."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
