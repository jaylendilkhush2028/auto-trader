"""Backlog idea #1965 (ibs_reversion). Generated from research/backlog.jsonl.

Buy when IBS < 0.2, sell when IBS > 0.8 or after 5 days (the seed ibs_mean_reversion rule) on SPY/QQQ/IWM/DIA | mutation: add overlay (half size in high-volatility markets) | mutation: same rule on qqq | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1965
    family = "ibs_reversion"
    description = "Buy when IBS < 0.2, sell when IBS > 0.8 or after 5 days (the seed ibs_mean_reversion rule) on SPY/QQQ/IWM/DIA | mutation: add overlay (half size in high-volatility markets) | mutation: same rule on qqq | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {}
    overlays = ['crash_vol', 'market_trend']
