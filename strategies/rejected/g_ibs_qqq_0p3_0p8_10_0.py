"""Backlog idea #3807 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.3, sell when IBS > 0.8 or after 10 days
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 3807
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.3, sell when IBS > 0.8 or after 10 days"
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["QQQ"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.8, 'max_hold': 10, 'trend': 0}
    overlays = []
