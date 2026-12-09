"""Backlog idea #45977 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, momentum_last tilt 20% on 30m bars | variation: 30m -> 1h bars; tilt 0.2 -> 0.14; tilt 0.14 -> 0.175.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 45977
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'momentum_last', 'signal_params': {'first_minutes': 30, 'hold_minutes': 30}, 'core': 0.8, 'tilt': 0.175, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, momentum_last tilt 20% on 30m bars | variation: 30m -> 1h bars; tilt 0.2 -> 0.14; tilt 0.14 -> 0.175.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
