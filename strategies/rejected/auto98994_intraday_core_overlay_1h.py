"""Backlog idea #98994 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QQQ, 200-day trend filter, noise_area tilt 20% on 1h bars | variation: tilt 0.3 -> 0.375; tilt 0.375 -> 0.75.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 98994
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 2.4, 'tilt': 0.75, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QQQ, 200-day trend filter, noise_area tilt 20% on 1h bars | variation: tilt 0.3 -> 0.375; tilt 0.375 -> 0.75.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
