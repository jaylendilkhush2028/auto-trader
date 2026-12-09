"""Backlog idea #31881 (intraday_pa_ict_2022, 15m bars). Generated from research/backlog.jsonl.

ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | common idea: market SPY -> IWM.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves show their positioning.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31881
    rule = 'pa_ict_2022'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "ICT 2022 mentorship model / market maker buy model: (1) sell-side liquidity is taken (a low below the (intraday bars, flat at the close) SPY on 15m bars, settings {'short': True} | common idea: market SPY -> IWM."
    source = 'see docstring'
