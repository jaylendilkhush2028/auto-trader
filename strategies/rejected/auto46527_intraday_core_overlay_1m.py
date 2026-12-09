"""Backlog idea #46527 (intraday_core_overlay, 1m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, 200-day trend filter, noise_area tilt 20% on 15m bars | variation: tilt 0.2 -> 0.3; 15m -> 1m bars; core 0.8 -> 1.0.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46527
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '1m'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 1.0, 'tilt': 0.3, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, 200-day trend filter, noise_area tilt 20% on 15m bars | variation: tilt 0.2 -> 0.3; 15m -> 1m bars; core 0.8 -> 1.0.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
