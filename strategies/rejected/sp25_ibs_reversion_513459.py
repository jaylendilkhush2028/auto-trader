"""Backlog idea #515203 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.1, sell when IBS > 0.7 or after 10 days | sprint 25 (mean_reversion) variation: entry 0.15 -> 0.3; QQQ -> TQQQ; max_hold 15 -> 8.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 515203
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.1, sell when IBS > 0.7 or after 10 days | sprint 25 (mean_reversion) variation: entry 0.15 -> 0.3; QQQ -> TQQQ; max_hold 15 -> 8."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["TQQQ"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.7, 'max_hold': 8, 'trend': 0}
    overlays = []
