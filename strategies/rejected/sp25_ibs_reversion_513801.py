"""Backlog idea #515545 (ibs_reversion). Generated from research/backlog.jsonl.

Buy XLK when IBS < 0.2, sell when IBS > 0.7 or after 10 days | sprint 25 (mean_reversion) variation: exit 0.875 -> 0.438; XLK -> TQQQ; exit 0.438 -> 0.876.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515545
    family = "ibs_reversion"
    description = "Buy XLK when IBS < 0.2, sell when IBS > 0.7 or after 10 days | sprint 25 (mean_reversion) variation: exit 0.875 -> 0.438; XLK -> TQQQ; exit 0.438 -> 0.876."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.2, 'exit': 0.876, 'max_hold': 10, 'trend': 0}
    overlays = []
