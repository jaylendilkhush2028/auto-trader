"""Backlog idea #374649 (ibs_reversion). Generated from research/backlog.jsonl.

Buy QQQ when IBS < 0.2, sell when IBS > 0.7 or after 10 days | slight adjustment: entry 0.2 -> 0.32; + atr filter exit.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 374649
    family = "ibs_reversion"
    description = "Buy QQQ when IBS < 0.2, sell when IBS > 0.7 or after 10 days | slight adjustment: entry 0.2 -> 0.32; + atr filter exit."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SSO", "SPY"]
    trade_symbols = ["SSO"]
    params = {'entry': 0.32, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = ['crash_vol', 'atr_filter']
