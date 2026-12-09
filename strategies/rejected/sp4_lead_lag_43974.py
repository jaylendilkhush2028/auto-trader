"""Backlog idea #44808 (lead_lag). Generated from research/backlog.jsonl.

Hold QQQ when high-yield credit rose over the last 40 days, else SHY | sprint 4 (pairs_stat_arb) variation: QQQ -> QLD; QLD -> SSO; SSO -> QLD.
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 44808
    family = "lead_lag"
    description = "Hold QQQ when high-yield credit rose over the last 40 days, else SHY | sprint 4 (pairs_stat_arb) variation: QQQ -> QLD; QLD -> SSO; SSO -> QLD."
    source = "Hong, Torous & Valkanov, 'Do industries lead stock markets?' (JFE 2007) https://doi.org/10.1016/j.jfineco.2005.09.010"
    symbols = ["HYG", "QQQ", "SHY", "SPY", "QLD", "SSO"]
    trade_symbols = ["QLD", "SHY"]
    params = {'leader': 'HYG', 'n': 50, 'risk_on': ['QLD'], 'risk_off': ['SHY'], 'invert': False}
    overlays = ['market_trend']
