"""Backlog idea #53977 (intraday_core_overlay, 30m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of SPY, vwap_trend tilt 40% on 1h bars | variation: core 0.75 -> 0.9375; tilt 0.4 -> 0.6; tilt 0.6 -> 1.2.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 53977
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '30m'
    flat_overnight = False
    params = {'signal': 'vwap_trend', 'signal_params': {}, 'core': 0.9375, 'tilt': 1.2, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of SPY, vwap_trend tilt 40% on 1h bars | variation: core 0.75 -> 0.9375; tilt 0.4 -> 0.6; tilt 0.6 -> 1.2.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
