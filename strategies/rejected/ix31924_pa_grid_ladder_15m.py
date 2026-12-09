"""Backlog idea #31924 (intraday_pa_grid_ladder, 15m bars). Generated from research/backlog.jsonl.

[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) SPY on 15m bars, settings {'step': 0.003} | common idea: market SPY -> IWM.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 31924
    rule = 'pa_grid_ladder'
    symbols = ['IWM']
    timeframe = '15m'
    flat_overnight = True
    params = {'step': 0.003}
    description = "[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) SPY on 15m bars, settings {'step': 0.003} | common idea: market SPY -> IWM."
    source = "Grid trading as described in Aloud, 'The Grid Trading Strategy' and exchange grid bots; bounded long-only version"
