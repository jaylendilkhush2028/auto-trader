"""Backlog idea #9782 (ibs_reversion). Generated from research/backlog.jsonl.

Buy SMH when IBS < 0.3, sell when IBS > 0.7 or after 10 days | mutation: entry 0.3 -> 0.45.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9782
    family = "ibs_reversion"
    description = "Buy SMH when IBS < 0.3, sell when IBS > 0.7 or after 10 days | mutation: entry 0.3 -> 0.45."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.45, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = []
