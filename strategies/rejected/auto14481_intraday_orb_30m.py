"""Backlog idea #14481 (intraday_orb, 30m bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. SMH on 30m bars, settings {'range_minutes': 30, 'stop': True} | variation: SMH -> TQQQ; range_minutes 30 -> 38.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14481
    rule = 'orb'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = True
    params = {'range_minutes': 38, 'stop': True}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. SMH on 30m bars, settings {'range_minutes': 30, 'stop': True} | variation: SMH -> TQQQ; range_minutes 30 -> 38."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
