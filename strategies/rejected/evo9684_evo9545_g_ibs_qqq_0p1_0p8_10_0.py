"""Backlog idea #9684 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.1, sell when IBS > 0.8 or after 10 days | mutation: entry 0.1 -> 0.15 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9684
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.1, sell when IBS > 0.8 or after 10 days | mutation: entry 0.1 -> 0.15 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["QQQ", "SPY"]
    trade_symbols = ["QQQ"]
    params = {'entry': 0.15, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = ['market_trend']
