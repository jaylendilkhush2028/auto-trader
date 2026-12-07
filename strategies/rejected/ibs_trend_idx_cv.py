"""Backlog idea #85 (ibs_reversion). Generated from research/backlog.jsonl.

IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 85
    family = "ibs_reversion"
    description = "IBS < 0.2 entry only above the 200-day; exit IBS > 0.8 or 5 days (half size when market volatility is in its top 20%) on SPY/QQQ/IWM/DIA."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {'trend': 200}
    overlays = ['crash_vol']
