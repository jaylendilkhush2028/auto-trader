"""Backlog idea #234502 (intraday_core_overlay, 5m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SPY, 200-day trend filter, orb tilt 20% on 5m bars | variation: SMH -> UPRO; 15m -> 5m bars; tilt 0.1792 -> 0.2688.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 234502
    rule = 'core_overlay'
    symbols = ['UPRO']
    timeframe = '5m'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 5}, 'core': 8.4375, 'tilt': 0.2688, 'trend_days': 218, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SPY, 200-day trend filter, orb tilt 20% on 5m bars | variation: SMH -> UPRO; 15m -> 5m bars; tilt 0.1792 -> 0.2688.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
