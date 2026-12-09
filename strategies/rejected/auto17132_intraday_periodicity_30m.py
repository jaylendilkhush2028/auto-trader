"""Backlog idea #17132 (intraday_periodicity, 30m bars). Generated from research/backlog.jsonl.

Intraday periodicity: hold each half hour in the direction of the same half hour's average return over the last 40 days, only when it beats a 3 bp cost hurdle. DIA on 1h bars, settings {'lookback': 20, 'min_edge_bps': 5.0} | variation: 1h -> 30m bars; min_edge_bps 10.0 -> 20.0; DIA -> TLT.
Why it might work: institutions trade at the same time of day, so a half hour's return tends to repeat on later days.
"""
from autotrader.intraday_rules import IntradayRule


class Idea(IntradayRule):
    backlog_id = 17132
    rule = 'periodicity'
    symbols = ['TLT']
    timeframe = '30m'
    flat_overnight = True
    params = {'lookback': 14, 'min_edge_bps': 20.0}
    description = "Intraday periodicity: hold each half hour in the direction of the same half hour's average return over the last 40 days, only when it beats a 3 bp cost hurdle. DIA on 1h bars, settings {'lookback': 20, 'min_edge_bps': 5.0} | variation: 1h -> 30m bars; min_edge_bps 10.0 -> 20.0; DIA -> TLT."
    source = "Heston, Korajczyk & Sadka, 'Intraday Patterns in the Cross-section of Stock Returns', Journal of Finance 65(4), 2010 https://doi.org/10.1111/j.1540-6261.2010.01573.x"
