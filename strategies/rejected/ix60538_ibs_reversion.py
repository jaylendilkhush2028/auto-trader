"""Backlog idea #60538 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.2, sell when IBS > 0.8 or after 10 days | slight adjustment: exit 0.56 -> 0.896.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 60538
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.2, sell when IBS > 0.8 or after 10 days | slight adjustment: exit 0.56 -> 0.896."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.896, 'max_hold': 10, 'trend': 0}
    overlays = []
