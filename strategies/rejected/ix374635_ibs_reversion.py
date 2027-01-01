"""Backlog idea #374635 (ibs_reversion). Generated from research/backlog.jsonl.

Buy XLK when IBS < 0.2, sell when IBS > 0.8 or after 10 days | slight adjustment: max_hold 10 -> 6; + scale out exit.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374635
    family = "ibs_reversion"
    description = "Buy XLK when IBS < 0.2, sell when IBS > 0.8 or after 10 days | slight adjustment: max_hold 10 -> 6; + scale out exit."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["XLK", "SPY"]
    trade_symbols = ["XLK"]
    params = {'entry': 0.2, 'exit': 0.28, 'max_hold': 6, 'trend': 0}
    overlays = ['market_trend', 'scale_out']
