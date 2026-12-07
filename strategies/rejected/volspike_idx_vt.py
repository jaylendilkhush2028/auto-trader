"""Backlog idea #14 (vol_spike_reversion). Generated from research/backlog.jsonl.

Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 14
    family = "vol_spike_reversion"
    description = "Buy when 5-day volatility is in its top 10% for the year and price is under its 10-day average; sell above it (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA."
    source = "Nagel, 'Evaporating Liquidity' (RFS 2012): reversal pays most when volatility spikes https://doi.org/10.1093/rfs/hhs066"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
