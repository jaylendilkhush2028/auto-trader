"""Backlog idea #17684 (intraday_periodicity, 5m bars). Generated from research/backlog.jsonl.

Intraday periodicity: hold each half hour in the direction of the same half hour's average return over the last 40 days, only when it beats a 3 bp cost hurdle. SPY on 5m bars, settings {'lookback': 60, 'min_edge_bps': 5.0} | variation: min_edge_bps 5.0 -> 7.5.
Why it might work: institutions trade at the same time of day, so a half hour's return tends to repeat on later days.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17684
    rule = 'periodicity'
    symbols = ['SPY']
    timeframe = '5m'
    flat_overnight = True
    params = {'lookback': 60, 'min_edge_bps': 7.5}
    description = "Intraday periodicity: hold each half hour in the direction of the same half hour's average return over the last 40 days, only when it beats a 3 bp cost hurdle. SPY on 5m bars, settings {'lookback': 60, 'min_edge_bps': 5.0} | variation: min_edge_bps 5.0 -> 7.5."
    source = "Heston, Korajczyk & Sadka, 'Intraday Patterns in the Cross-section of Stock Returns', Journal of Finance 65(4), 2010 https://doi.org/10.1111/j.1540-6261.2010.01573.x"
