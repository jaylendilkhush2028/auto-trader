"""Backlog idea #39146 (intraday_pa_ict_2022, 30m bars). Generated from research/backlog.jsonl.

ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True} | slight adjustment: market QQQ -> SMH; 15m -> 30m bars.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39146
    rule = 'pa_ict_2022'
    symbols = ['SMH']
    timeframe = '30m'
    flat_overnight = True
    params = {'short': True}
    description = "ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True} | slight adjustment: market QQQ -> SMH; 15m -> 30m bars."
    source = 'see docstring'
