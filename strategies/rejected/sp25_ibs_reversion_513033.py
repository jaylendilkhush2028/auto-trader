"""Backlog idea #514777 (ibs_reversion). Generated from research/backlog.jsonl.

Buy when IBS < 0.2, sell when IBS > 0.8 or after 5 days (the seed ibs_mean_reversion rule) on SPY/QQQ/IWM/DIA | sprint 25 (mean_reversion) variation: max_hold 6 -> 8; XLK -> UPRO.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 514777
    family = "ibs_reversion"
    description = "Buy when IBS < 0.2, sell when IBS > 0.8 or after 5 days (the seed ibs_mean_reversion rule) on SPY/QQQ/IWM/DIA | sprint 25 (mean_reversion) variation: max_hold 6 -> 8; XLK -> UPRO."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["UPRO"]
    trade_symbols = []
    params = {'max_hold': 8}
    overlays = ['crash_vol']
