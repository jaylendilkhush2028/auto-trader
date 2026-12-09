"""Backlog idea #46090 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, 200-day trend filter, noise_area tilt 40% on 5m bars | variation: 1h -> 30m bars; core 0.6 -> 0.42; 30m -> 1h bars.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46090
    rule = 'core_overlay'
    symbols = ['SMH']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 0.42, 'tilt': 0.4, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, 200-day trend filter, noise_area tilt 40% on 5m bars | variation: 1h -> 30m bars; core 0.6 -> 0.42; 30m -> 1h bars.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
