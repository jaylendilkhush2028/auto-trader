"""Backlog idea #86560 (vrp_switch). Generated from research/backlog.jsonl.

[377-380 Volatility risk premium] Risk-on while VIX exceeds realized volatility. On ^VIX, SPY, TQQQ, SHY (daily), settings {'risk_on': ['TQQQ'], 'risk_off': ['SHY']} | slight adjustment: n default -> 12.
Why it might work: bond, credit and volatility markets price risk before stocks do.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 86560
    family = "vrp_switch"
    description = "[377-380 Volatility risk premium] Risk-on while VIX exceeds realized volatility. On ^VIX, SPY, TQQQ, SHY (daily), settings {'risk_on': ['TQQQ'], 'risk_off': ['SHY']} | slight adjustment: n default -> 12."
    source = "Bollerslev, Tauchen & Zhou, 'Expected Stock Returns and Variance Risk Premia' (RFS 2009) https://doi.org/10.1093/rfs/hhp008"
    symbols = ["^VIX", "SPY", "TQQQ", "SHY"]
    trade_symbols = ["TQQQ", "SHY"]
    params = {'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'n': 12}
    overlays = []
