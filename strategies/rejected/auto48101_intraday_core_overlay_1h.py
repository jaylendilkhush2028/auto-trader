"""Backlog idea #48101 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SSO, orb tilt 20% on 1h bars | variation: tilt 0.2 -> 0.25; core 0.64 -> 0.448.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 48101
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 60}, 'core': 0.448, 'tilt': 0.25, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of SSO, orb tilt 20% on 1h bars | variation: tilt 0.2 -> 0.25; core 0.64 -> 0.448.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
