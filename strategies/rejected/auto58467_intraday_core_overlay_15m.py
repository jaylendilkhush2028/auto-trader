"""Backlog idea #58467 (intraday_core_overlay, 15m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, noise_area tilt 40% on 15m bars | variation: core 0.6 -> 0.9; tilt 0.8 -> 0.56; tilt 0.56 -> 0.392.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 58467
    rule = 'core_overlay'
    symbols = ['SMH']
    timeframe = '15m'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 0.9, 'tilt': 0.392, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, noise_area tilt 40% on 15m bars | variation: core 0.6 -> 0.9; tilt 0.8 -> 0.56; tilt 0.56 -> 0.392.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
