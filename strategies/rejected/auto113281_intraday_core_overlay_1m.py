"""Backlog idea #113281 (intraday_core_overlay, 1m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SSO, 200-day trend filter, orb tilt 20% on 15m bars | variation: 1m -> 15m bars; 15m -> 1m bars; tilt 0.1075 -> 0.0752.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 113281
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '1m'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 15}, 'core': 3.2, 'tilt': 0.0752, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SSO, 200-day trend filter, orb tilt 20% on 15m bars | variation: 1m -> 15m bars; 15m -> 1m bars; tilt 0.1075 -> 0.0752.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
