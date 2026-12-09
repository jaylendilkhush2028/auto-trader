"""Backlog idea #18181 (intraday_orb, 1m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. TQQQ on 5m bars, settings {'range_minutes': 15, 'stop': False} | variation: 5m -> 15m bars; 15m -> 1m bars; range_minutes 15 -> 19.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 18181
    rule = 'orb'
    symbols = ['TQQQ']
    timeframe = '1m'
    flat_overnight = True
    params = {'range_minutes': 19, 'stop': False}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. TQQQ on 5m bars, settings {'range_minutes': 15, 'stop': False} | variation: 5m -> 15m bars; 15m -> 1m bars; range_minutes 15 -> 19."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
