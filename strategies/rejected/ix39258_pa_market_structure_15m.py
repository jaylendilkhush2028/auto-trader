"""Backlog idea #39258 (intraday_pa_market_structure, 15m bars). Generated from research/backlog.jsonl.

[6 Market structure] Swing-point structure: buy breaks of the last swing high (BOS in an uptrend or CHoCH after a downtrend), exit on a break of the last swing low (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True} | common idea: market QQQ -> IWM.
Why it might work: large players need liquidity: sweeps of obvious highs/lows and fast one-sided moves can show where they are positioned.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39258
    rule = 'pa_market_structure'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'short': True}
    description = "[6 Market structure] Swing-point structure: buy breaks of the last swing high (BOS in an uptrend or CHoCH after a downtrend), exit on a break of the last swing low (intraday bars, flat at the close) QQQ on 15m bars, settings {'short': True} | common idea: market QQQ -> IWM."
    source = 'Lo, Mamaysky & Wang (J. Finance 2000) kernel swing detection; Dow theory higher highs/lows https://doi.org/10.1111/0022-1082.00265'
