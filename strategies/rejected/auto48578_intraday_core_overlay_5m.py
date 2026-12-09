"""Backlog idea #48578 (intraday_core_overlay, 5m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, 200-day trend filter, vwap_trend tilt 20% on 15m bars | variation: tilt 0.2 -> 0.4; 15m -> 5m bars; core 0.8 -> 1.6.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 48578
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '5m'
    flat_overnight = False
    params = {'signal': 'vwap_trend', 'signal_params': {}, 'core': 1.6, 'tilt': 0.4, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, 200-day trend filter, vwap_trend tilt 20% on 15m bars | variation: tilt 0.2 -> 0.4; 15m -> 5m bars; core 0.8 -> 1.6.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
