"""Backlog idea #371102 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.2, sell when IBS > 0.8 or after 5 days | slight adjustment: market QQQ -> UPRO; + breakeven exit.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371102
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.2, sell when IBS > 0.8 or after 5 days | slight adjustment: market QQQ -> UPRO; + breakeven exit."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.14, 'exit': 0.64, 'max_hold': 18, 'trend': 0}
    overlays = ['breakeven']
