"""Backlog idea #48215 (intraday_core_overlay, 30m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, 200-day trend filter, vwap_trend tilt 40% on 30m bars | variation: QLD -> XLK; tilt 0.4 -> 0.2; core 1.2 -> 1.5.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 48215
    rule = 'core_overlay'
    symbols = ['XLK']
    timeframe = '30m'
    flat_overnight = False
    params = {'signal': 'vwap_trend', 'signal_params': {}, 'core': 1.5, 'tilt': 0.2, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of QLD, 200-day trend filter, vwap_trend tilt 40% on 30m bars | variation: QLD -> XLK; tilt 0.4 -> 0.2; core 1.2 -> 1.5.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
