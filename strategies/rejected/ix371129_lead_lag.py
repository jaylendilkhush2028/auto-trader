"""Backlog idea #371129 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY | slight adjustment: n 40 -> 64; + chandelier exit.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 371129
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY | slight adjustment: n 40 -> 64; + chandelier exit."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "XLY", "QLD", "IEF"]
    trade_symbols = ["QLD", "IEF"]
    params = {'leader': 'HYG', 'n': 64, 'risk_on': ['QLD'], 'risk_off': ['IEF'], 'invert': False}
    overlays = ['market_trend', 'chandelier']
