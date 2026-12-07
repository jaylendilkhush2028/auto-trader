"""Backlog idea #69 (ibs_rsi_combo). Generated from research/backlog.jsonl.

Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 69
    family = "ibs_rsi_combo"
    description = "Buy when IBS < 0.25 AND RSI(2) < 25 above the 200-day; exit on IBS > 0.75 or RSI > 70 (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Pagonidis (NAAIM 2014) IBS combined with Connors RSI(2) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = ['crash_vol']
