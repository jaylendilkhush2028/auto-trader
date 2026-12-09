"""Backlog idea #46305 (intraday_core_overlay, 30m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, 200-day trend filter, noise_area tilt 40% on 30m bars | variation: tilt 0.4 -> 0.6; tilt 0.6 -> 0.42; trend_days 200 -> 140.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46305
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '30m'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 0.6, 'tilt': 0.42, 'trend_days': 140, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, 200-day trend filter, noise_area tilt 40% on 30m bars | variation: tilt 0.4 -> 0.6; tilt 0.6 -> 0.42; trend_days 200 -> 140.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
