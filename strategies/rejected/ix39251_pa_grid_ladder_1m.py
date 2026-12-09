"""Backlog idea #39251 (intraday_pa_grid_ladder, 1m bars). Generated from research/backlog.jsonl.

[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) QQQ on 1h bars, settings {'step': 0.005} | common idea: market UPRO -> SPY; 30m -> 1m bars.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 39251
    rule = 'pa_grid_ladder'
    symbols = ['SPY']
    timeframe = '1m'
    flat_overnight = True
    params = {'step': 0.0074}
    description = "[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) QQQ on 1h bars, settings {'step': 0.005} | common idea: market UPRO -> SPY; 30m -> 1m bars."
    source = "Grid trading as described in Aloud, 'The Grid Trading Strategy' and exchange grid bots; bounded long-only version"
