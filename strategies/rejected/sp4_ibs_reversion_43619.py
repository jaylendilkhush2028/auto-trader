"""Backlog idea #44453 (ibs_reversion). Generated from research/backlog.jsonl.

Buy XLK when IBS < 0.2, sell when IBS > 0.7 or after 10 days | sprint 4 (mean_reversion) variation: exit 0.875 -> 0.612; XLK -> UPRO; entry 0.16 -> 0.112.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44453
    family = "ibs_reversion"
    description = "Buy XLK when IBS < 0.2, sell when IBS > 0.7 or after 10 days | sprint 4 (mean_reversion) variation: exit 0.875 -> 0.612; XLK -> UPRO; entry 0.16 -> 0.112."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'entry': 0.112, 'exit': 0.612, 'max_hold': 7, 'trend': 0}
    overlays = []
