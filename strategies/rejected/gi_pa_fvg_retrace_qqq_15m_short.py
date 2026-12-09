"""Backlog idea #13307 (intraday_pa_fvg_retrace, 15m bars). Generated from research/backlog.jsonl.

[7 Fair value gap] Buy the first retrace into a three-candle gap left by a strong move, stop below the gap, 2R target (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 13307
    rule = 'pa_fvg_retrace'
    symbols = ['QQQ']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[7 Fair value gap] Buy the first retrace into a three-candle gap left by a strong move, stop below the gap, 2R target (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True}."
    source = "ICT (Michael Huddleston) mentorship concepts, mechanical definitions after LuxAlgo's concept library https://www.luxalgo.com/library/concept/unicorn/"
