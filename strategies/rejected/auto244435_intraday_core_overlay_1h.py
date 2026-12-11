"""Backlog idea #244435 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, 200-day trend filter, orb tilt 20% on 15m bars | variation: tilt 0.1575 -> 0.1102; tilt 0.1102 -> 0.0882; tilt 0.0882 -> 0.0706.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 244435
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 15}, 'core': 1.5625, 'tilt': 0.0706, 'trend_days': 226, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, 200-day trend filter, orb tilt 20% on 15m bars | variation: tilt 0.1575 -> 0.1102; tilt 0.1102 -> 0.0882; tilt 0.0882 -> 0.0706.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
