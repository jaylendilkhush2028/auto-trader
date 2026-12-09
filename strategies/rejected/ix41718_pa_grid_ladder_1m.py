"""Backlog idea #41718 (intraday_pa_grid_ladder, 1m bars). Generated from research/backlog.jsonl.

[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) SPY on 1h bars, settings {'step': 0.005} | slight adjustment: market SPY -> IWM; n default -> 16; 1h -> 1m bars.
Why it might work: prices of closely related assets, or a price and its own average, are pulled back together by arbitrage capital.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 41718
    rule = 'pa_grid_ladder'
    symbols = ['IWM']
    timeframe = '1m'
    flat_overnight = True
    params = {'step': 0.005, 'n': 16}
    description = "[43 Grid] Long-only grid: buy a level every `step` below the centre, sell each a step higher, capped at `levels` (intraday bars, flat at the close) SPY on 1h bars, settings {'step': 0.005} | slight adjustment: market SPY -> IWM; n default -> 16; 1h -> 1m bars."
    source = "Grid trading as described in Aloud, 'The Grid Trading Strategy' and exchange grid bots; bounded long-only version"
