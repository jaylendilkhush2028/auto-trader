"""Backlog idea #54897 (intraday_core_overlay, 30m bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 40% of QLD with a 200-day trend filter, noise_area tilt 50% on 30m bars | slight adjustment: market QLD -> TQQQ.
Why it might work: Smaller leveraged core: keep the excess return, bring drawdown under 20%..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 54897
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '30m'
    flat_overnight = False
    params = {'signal': 'noise_area', 'signal_params': {}, 'core': 0.4, 'tilt': 0.5, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 40% of QLD with a 200-day trend filter, noise_area tilt 50% on 30m bars | slight adjustment: market QLD -> TQQQ.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
