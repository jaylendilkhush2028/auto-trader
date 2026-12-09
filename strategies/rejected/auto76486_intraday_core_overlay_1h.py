"""Backlog idea #76486 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, noise_area tilt 20% on 30m bars | variation: tilt 0.35 -> 0.4375; 30m -> 1h bars; core 0.896 -> 1.792.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 76486
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 1.792, 'tilt': 0.4375, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, noise_area tilt 20% on 30m bars | variation: tilt 0.35 -> 0.4375; 30m -> 1h bars; core 0.896 -> 1.792.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
