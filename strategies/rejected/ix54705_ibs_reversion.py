"""Backlog idea #54705 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.2, sell when IBS > 0.7 or after 5 days | slight adjustment: market QQQ -> QLD.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 54705
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.2, sell when IBS > 0.7 or after 5 days | slight adjustment: market QQQ -> QLD."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["QLD"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.7, 'max_hold': 5, 'trend': 0}
    overlays = []
