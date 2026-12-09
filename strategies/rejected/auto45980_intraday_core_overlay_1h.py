"""Backlog idea #45980 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QQQ, 200-day trend filter, momentum_last tilt 20% on 1h bars | variation: trend_days 200 -> 140; 1h -> 30m bars; 30m -> 1h bars.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 45980
    rule = 'core_overlay'
    symbols = ['QQQ']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'momentum_last', 'signal_params': {'first_minutes': 60, 'hold_minutes': 60}, 'core': 0.8, 'tilt': 0.2, 'trend_days': 140, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QQQ, 200-day trend filter, momentum_last tilt 20% on 1h bars | variation: trend_days 200 -> 140; 1h -> 30m bars; 30m -> 1h bars.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
