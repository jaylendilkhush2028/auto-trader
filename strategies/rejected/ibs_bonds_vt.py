"""Backlog idea #305 (ibs_reversion). Generated from research/backlog.jsonl.

Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on 8 bond ETFs.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 305
    family = "ibs_reversion"
    description = "Buy when the close is in the bottom 20% of the day's range (IBS < 0.2), sell when IBS > 0.8 or after 5 days (positions sized to 10% target volatility) on 8 bond ETFs."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["TLT", "IEF", "SHY", "LQD", "HYG", "TIP", "AGG", "EMB"]
    trade_symbols = []
    params = {}
    overlays = ['vol_target']
