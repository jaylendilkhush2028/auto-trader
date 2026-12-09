"""Backlog idea #76408 (intraday_core_overlay, 1h bars). Generated from research/backlog.jsonl.

Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, momentum_last tilt 20% on 1h bars | variation: QLD -> TQQQ; core 3.6 -> 5.4; 30m -> 1h bars.
Why it might work: Intraday rules alone miss the overnight and trend return; a held core keeps it..
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 76408
    rule = 'core_overlay'
    symbols = ['TQQQ']
    timeframe = '1h'
    flat_overnight = False
    params = {'signal': 'momentum_last', 'signal_params': {'first_minutes': 60, 'hold_minutes': 60}, 'core': 5.4, 'tilt': 0.14, 'trend_days': 0, 'long_only': True}
    description = 'Core + intraday tilt: hold a core position overnight (only above its 200-day average when the trend filter is on) and add to it during the day when a published intraday rule is long. Core 80% of QLD, momentum_last tilt 20% on 1h bars | variation: QLD -> TQQQ; core 3.6 -> 5.4; 30m -> 1h bars.'
    source = "Faber, 'A Quantitative Approach to Tactical Asset Allocation' (2007); Zarattini, Aziz & Barbon (2024) noise area; Gao, Han, Li & Zhou (JFE 2018) intraday momentum; Zarattini & Aziz (2023) ORB / VWAP https://papers.ssrn.com/abstract=962461"
