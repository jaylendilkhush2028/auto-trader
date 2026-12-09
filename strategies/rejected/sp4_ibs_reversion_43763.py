"""Backlog idea #44597 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.1, sell when IBS > 0.7 or after 10 days | sprint 4 (mean_reversion) variation: exit 0.7 -> 0.875.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44597
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.1, sell when IBS > 0.7 or after 10 days | sprint 4 (mean_reversion) variation: exit 0.7 -> 0.875."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["TQQQ", "SPY"]
    trade_symbols = ["TQQQ"]
    params = {'entry': 0.15, 'exit': 0.875, 'max_hold': 15, 'trend': 0}
    overlays = ['crash_vol']
