"""Backlog idea #742 (williams_r). Generated from research/backlog.jsonl.

Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on 18 country ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 742
    family = "williams_r"
    description = "Buy when Williams %R(10) < -90 above the 200-day, sell above -30 (positions sized to 10% target volatility) on 18 country ETFs."
    source = "Williams, %R oscillator (1973); Connors & Alvarez (2008)"
    symbols = ["EWJ", "EWG", "EWU", "EWC", "EWA", "EWH", "EWS", "EWT", "EWY", "EWZ", "EWW", "EWL", "EWP", "EWQ", "EWI", "EWN", "EWD", "FXI"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
