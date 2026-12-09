"""Backlog idea #14574 (intraday_orb, 1h bars). Generated from research/backlog.jsonl.

Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. UPRO on 1h bars, settings {'range_minutes': 60, 'stop': True} | variation: range_minutes 60 -> 48; range_minutes 48 -> 24.
Why it might work: the opening range absorbs overnight news; a break of it shows which side is in control for the day.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 14574
    rule = 'orb'
    symbols = ['UPRO']
    timeframe = '1h'
    flat_overnight = True
    params = {'range_minutes': 24, 'stop': True}
    description = "Opening range breakout: trade the direction of the opening range candle, stop at the far side of the range, flat at the close. UPRO on 1h bars, settings {'range_minutes': 60, 'stop': True} | variation: range_minutes 60 -> 48; range_minutes 48 -> 24."
    source = "Zarattini & Aziz, 'Can Day Trading Really Be Profitable? Evidence of Sustainable Long-term Profits from Opening Range Breakout (ORB) Day Trading Strategy', SSRN 4416622 (2023) https://papers.ssrn.com/abstract=4416622"
