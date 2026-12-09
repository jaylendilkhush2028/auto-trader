"""Backlog idea #9881 (ibs_reversion). Generated from research/backlog.jsonl.

Buy SMH when IBS < 0.3, sell when IBS > 0.8 or after 10 days | mutation: exit 0.8 -> 0.4 | mutation: add overlay (sized to 10% target volatility).
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9881
    family = "ibs_reversion"
    description = "Buy SMH when IBS < 0.3, sell when IBS > 0.8 or after 10 days | mutation: exit 0.8 -> 0.4 | mutation: add overlay (sized to 10% target volatility)."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SMH"]
    trade_symbols = []
    params = {'entry': 0.3, 'exit': 0.4, 'max_hold': 10, 'trend': 0}
    overlays = ['vol_target']
