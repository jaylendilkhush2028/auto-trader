"""Backlog idea #46584 (intraday_core_overlay, 5m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, orb tilt 40% on 5m bars | variation: core 0.6 -> 0.9; tilt 0.4 -> 0.32; tilt 0.32 -> 0.224.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 46584
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '5m'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 5}, 'core': 0.9, 'tilt': 0.224, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, orb tilt 40% on 5m bars | variation: core 0.6 -> 0.9; tilt 0.4 -> 0.32; tilt 0.32 -> 0.224.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
