"""Backlog idea #1777 (ibs_reversion). Generated from research/backlog.jsonl.

IBS < 0.2 entry, IBS > 0.8 exit, sized to 15% target volatility (the seed vol_managed_ibs rule) (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA.
Why it might work: liquidity providers get paid for absorbing short-term selling, so oversold ETFs bounce.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1777
    family = "ibs_reversion"
    description = "IBS < 0.2 entry, IBS > 0.8 exit, sized to 15% target volatility (the seed vol_managed_ibs rule) (positions sized to 10% target volatility) on SPY/QQQ/IWM/DIA."
    source = "Pagonidis, 'The IBS Effect: Mean Reversion in Equity ETFs' (NAAIM 2014) https://www.naaim.org/wp-content/uploads/2014/04/00V_Alexander_Pagonidis_The-IBS-Effect-Mean-Reversion-in-Equity-ETFs-1.pdf"
    symbols = ["SPY", "QQQ", "IWM", "DIA"]
    trade_symbols = []
    params = {}
    overlays = [['vol_target', {'target': 0.15}]]
