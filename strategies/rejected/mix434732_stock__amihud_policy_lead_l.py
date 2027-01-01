"""Backlog idea #434732 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp23_stock_bond_corr_regime_431943; ix374720_amihud_regime; ix374692_policy_stance_regime; ix371188_lead_lag.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 434732
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp23_stock_bond_corr_regime_431943; ix374720_amihud_regime; ix374692_policy_stance_regime; ix371188_lead_lag."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "TLT", "IEF", "TQQQ", "IWM", "UPRO", "QQQ", "SHY", "BIL", "XLP", "HYG", "SPY", "GLD"]
    trade_symbols = ["XLK", "TLT", "IEF", "TQQQ", "QQQ", "XLP"]
    params = {'parts': [{'family': 'stock_bond_corr_regime', 'symbols': ['XLK', 'TLT', 'IEF', 'TQQQ'], 'params': {'eq': 'TQQQ', 'bond': 'TLT', 'n': 6, 'trend': 225}, 'overlays': [], 'trade_symbols': None}, {'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT', 'QQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'QQQ', 'risk_off': 'TLT', 'n': 8, 'lookback': 252, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': ['kelly'], 'trade_symbols': ['QQQ', 'TLT']}, {'family': 'policy_stance_regime', 'symbols': ['SHY', 'BIL', 'IEF', 'QQQ', 'XLP'], 'params': {'gauge': 'both', 'risk_on': 'QQQ', 'risk_off': 'XLP', 'n': 63, 'signal': 'ret', 'thr': 0.008, 'lookback': 252, 'scale': False, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['QQQ', 'XLP']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'IEF', 'SPY', 'GLD', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 48, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['market_trend', 'crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
