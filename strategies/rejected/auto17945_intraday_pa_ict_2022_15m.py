"""Backlog idea #17945 (intraday_pa_ict_2022, 15m bars). Generated from research/backlog.jsonl.

ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the (intraday bars, flat at the close) QQQ on 5m bars, settings {'short': True, 'bias': 'daily'} | variation: 5m -> 15m bars.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17945
    rule = 'pa_ict_2022'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True, 'bias': 'daily'}
    description = "ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the (intraday bars, flat at the close) QQQ on 5m bars, settings {'short': True, 'bias': 'daily'} | variation: 5m -> 15m bars."
    source = 'see docstring'
