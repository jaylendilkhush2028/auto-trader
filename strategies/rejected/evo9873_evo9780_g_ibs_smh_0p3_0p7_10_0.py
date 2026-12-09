"""Backlog idea #9873 (ibs_reversion). Generated from research/backlog.jsonl.

Buy SMH when IBS < 0.3, sell when IBS > 0.7 or after 10 days | mutation: add overlay (half size in high-volatility markets) | mutation: entry 0.3 -> 0.45.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 9873
    family = "ibs_reversion"
    description = "Buy SMH when IBS < 0.3, sell when IBS > 0.7 or after 10 days | mutation: add overlay (half size in high-volatility markets) | mutation: entry 0.3 -> 0.45."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SMH", "SPY"]
    trade_symbols = ["SMH"]
    params = {'entry': 0.45, 'exit': 0.7, 'max_hold': 10, 'trend': 0}
    overlays = ['crash_vol']
