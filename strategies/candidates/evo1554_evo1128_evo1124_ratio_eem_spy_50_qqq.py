"""Backlog idea #1554 (blend). Generated from research/backlog.jsonl.

Risk-on when the EM/US (EEM/SPY) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight).
Why it might work: other markets (credit, bonds, breadth, volatility) signal risk before stocks fall.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 1554
    family = "blend"
    description = "Risk-on when the EM/US (EEM/SPY) ratio is above its 50-day average: hold QQQ, else IEF on  | mutation: add overlay (half size in high-volatility markets) | mutation: add overlay (sized to 10% target volatility) | mutation: blend with evo1413_ratio_eem_spy_200_spy (equal weight)."
    source = "Gilchrist & Zakrajsek, 'Credit Spreads and Business Cycle Fluctuations' (AER 2012); Stangl, Jacobsen & Visaltanachoti, sector rotation https://doi.org/10.1257/aer.102.4.1692"
    symbols = ["EEM", "SPY", "QQQ", "IEF", "XLI", "XLU"]
    trade_symbols = ["QQQ", "IEF", "SPY"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'QQQ', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 50, 'risk_on': ['QQQ'], 'risk_off': ['IEF']}, 'overlays': ['crash_vol', 'vol_target'], 'trade_symbols': ['QQQ', 'IEF']}, {'family': 'ratio_regime', 'symbols': ['EEM', 'SPY', 'IEF'], 'params': {'num': 'EEM', 'den': 'SPY', 'n': 200, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'stock_bond_corr_regime', 'symbols': ['SPY', 'IEF'], 'params': {'eq': 'SPY', 'bond': 'IEF', 'trend': 300, 'n': 32}, 'overlays': ['crash_vol'], 'trade_symbols': None}, {'family': 'ratio_regime', 'symbols': ['XLI', 'XLU', 'SPY', 'IEF'], 'params': {'num': 'XLI', 'den': 'XLU', 'n': 100, 'risk_on': ['SPY'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}], 'risk_parity': False}
    overlays = []
