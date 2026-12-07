"""Backlog idea #225 (risk_parity_trend). Generated from research/backlog.jsonl.

Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on the 9 SPDR sectors.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 225
    family = "risk_parity_trend"
    description = "Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on the 9 SPDR sectors."
    source = "Clare, Seaton, Smith & Thomas, 'The trend is our friend: risk parity, momentum and trend following' (JBEF 2016) https://doi.org/10.1016/j.jbef.2016.01.002"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = []
    params = {}
    overlays = []
