"""Backlog idea #48240 (intraday_core_overlay, 30m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of SSO, momentum_last tilt 40% on 30m bars | variation: tilt 0.4 -> 0.5; core 0.6 -> 0.9; core 0.9 -> 1.35.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 48240
    rule = 'core_overlay'
    symbols = ['SSO']
    timeframe = '30m'
    flat_overnight = False
    params = {'signal': 'momentum_last', 'signal_params': {'first_minutes': 30, 'hold_minutes': 30}, 'core': 1.35, 'tilt': 0.5, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 60% of SSO, momentum_last tilt 40% on 30m bars | variation: tilt 0.4 -> 0.5; core 0.6 -> 0.9; core 0.9 -> 1.35.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
