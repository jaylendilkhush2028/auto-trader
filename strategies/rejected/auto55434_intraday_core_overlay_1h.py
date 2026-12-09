"""Backlog idea #55434 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 50% of QLD with a 200-day trend filter, orb tilt 50% on 1h bars | variation: core 0.5 -> 1.0.
Why it might work: Smaller leveraged core: keep the excess return, bring drawdown under 20%..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 55434
    rule = 'core_overlay'
    symbols = ['QLD']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'orb', 'signal_params': {'range_minutes': 60}, 'core': 1.0, 'tilt': 0.5, 'trend_days': 200, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 50% of QLD with a 200-day trend filter, orb tilt 50% on 1h bars | variation: core 0.5 -> 1.0.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
