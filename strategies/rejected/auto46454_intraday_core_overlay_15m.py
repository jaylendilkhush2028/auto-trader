"""Backlog idea #46454 (intraday_core_overlay, 15m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, noise_area tilt 40% on 15m bars | variation: QLD -> SMH; tilt 0.4 -> 0.2; tilt 0.2 -> 0.1.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46454
    rule = 'core_overlay'
    symbols = ['SMH']
    timeframe = '15m'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 0.6, 'tilt': 0.1, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, noise_area tilt 40% on 15m bars | variation: QLD -> SMH; tilt 0.4 -> 0.2; tilt 0.2 -> 0.1.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
