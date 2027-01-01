"""Backlog idea #371195 (vol_of_vol_regime). Generated from research/backlog.jsonl.

Measure how unstable the market's volatility itself has been (volatility of volatility) and step out of, or scale down, stocks when that instability is unusually high for the period | slight adjustment: q 0.6 -> 0.96.
Why it might work: investors demand a premium for not knowing how risky stocks are; spikes in vol-of-vol come before lower returns and sharp sell-offs even when the level of volatility still looks normal.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371195
    family = "vol_of_vol_regime"
    description = "Measure how unstable the market's volatility itself has been (volatility of volatility) and step out of, or scale down, stocks when that instability is unusually high for the period | slight adjustment: q 0.6 -> 0.96."
    source = "Baltussen, van Bekkum & van der Grient, 'Unknown unknowns: uncertainty about risk and stock returns' (JFQA 2018, cross-section; applied here to index timing); Huang, Schlag, Shaliastovich & Thimme, 'Volatility-of-volatility risk' (JFQA 2019) https://ideas.repec.org/a/cup/jfinqa/v53y2018i04p1615-1651_00.html"
    symbols = ["DIA", "GLD"]
    trade_symbols = ["DIA", "GLD"]
    params = {'gauge': 'DIA', 'risk_on': 'DIA', 'risk_off': 'GLD', 'vol_n': 5, 'vv_n': 126, 'kind': 'dlog', 'lookback': 504, 'q': 0.96, 'mode': 'switch', 'target': 1.5, 'trend': 50, 'freq': 'W'}
    overlays = []
