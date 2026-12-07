"""Backlog idea #818 (ibs_reversion). Generated from research/backlog.jsonl.

IBS < 0.2 entry only; exit IBS > 0.8 or 5 days (positions sized to 10% target volatility) on TLT.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 818
    family = "ibs_reversion"
    description = "IBS < 0.2 entry only; exit IBS > 0.8 or 5 days (positions sized to 10% target volatility) on TLT."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["TLT"]
    trade_symbols = []
    params = {'trend': 0}
    overlays = ['vol_target']
