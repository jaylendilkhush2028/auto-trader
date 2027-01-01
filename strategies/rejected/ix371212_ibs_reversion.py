"""Backlog idea #371212 (ibs_reversion). Generated from research/backlog.jsonl.

Buy XLK when IBS < 0.3, sell when IBS > 0.7 or after 10 days | slight adjustment: exit 0.7 -> 0.42.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371212
    family = "ibs_reversion"
    description = "Buy XLK when IBS < 0.3, sell when IBS > 0.7 or after 10 days | slight adjustment: exit 0.7 -> 0.42."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.42, 'max_hold': 10, 'trend': 0}
    overlays = []
