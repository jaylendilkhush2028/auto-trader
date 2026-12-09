"""Backlog idea #57909 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QQQ, noise_area tilt 40% on 1h bars | variation: core 1.8 -> 2.7; tilt 0.384 -> 0.192; 30m -> 1h bars.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 57909
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 2.7, 'tilt': 0.192, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QQQ, noise_area tilt 40% on 1h bars | variation: core 1.8 -> 2.7; tilt 0.384 -> 0.192; 30m -> 1h bars.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
