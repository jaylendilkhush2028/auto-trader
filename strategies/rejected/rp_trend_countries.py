"""Backlog idea #266 (risk_parity_trend). Generated from research/backlog.jsonl.

Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on 18 country ETFs.
Why it might work: the relative winners keep winning as capital flows follow performance.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 266
    family = "risk_parity_trend"
    description = "Inverse-volatility weights across assets above their 200-day; downtrending share goes to cash on 18 country ETFs."
    source = "Clare, Seaton, Smith & Thomas, 'The trend is our friend: risk parity, momentum and trend following' (JBEF 2016) https://doi.org/10.1016/j.jbef.2016.01.002"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = []
