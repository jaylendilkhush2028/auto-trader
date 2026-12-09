"""Backlog idea #39095 (intraday_pa_grid_ladder, 30m bars). Generated from research/backlog.jsonl.

[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) QQQ on 1h bars, settings {'step': 0.005} | common idea: market UPRO -> IWM.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39095
    rule = 'pa_grid_ladder'
    symbols = ['IWM']
    timeframe = '30m'
    flat_overnight = True
    params = {'step': 0.0074}
    description = "[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) QQQ on 1h bars, settings {'step': 0.005} | common idea: market UPRO -> IWM."
    source = "Grid trading as described in Aloud, 'The Grid Trading Strategy' and exchange grid bots; bounded long-only version"
