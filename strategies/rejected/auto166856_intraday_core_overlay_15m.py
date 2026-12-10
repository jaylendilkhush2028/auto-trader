"""Backlog idea #166856 (intraday_core_overlay, 15m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SSO, 200-day trend filter, orb tilt 20% on 15m bars | variation: tilt 0.0672 -> 0.0538; tilt 0.0538 -> 0.0269; tilt 0.0269 -> 0.0336.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 166856
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '15m'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 15}, 'core': 4.608, 'tilt': 0.0336, 'trend_days': 224, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SSO, 200-day trend filter, orb tilt 20% on 15m bars | variation: tilt 0.0672 -> 0.0538; tilt 0.0538 -> 0.0269; tilt 0.0269 -> 0.0336.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
