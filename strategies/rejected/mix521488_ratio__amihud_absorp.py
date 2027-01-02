"""Backlog idea #521488 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 3 market-beating ideas: g_ratio_smh_spy_200_qld_ief; auto490006_amihud_regime; sp25_absorption_regime_517220.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 521488
    family = "blend"
    description = "Random equal-weight blend of 3 market-beating ideas: g_ratio_smh_spy_200_qld_ief; auto490006_amihud_regime; sp25_absorption_regime_517220."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SMH", "SPY", "QLD", "IEF", "IWM", "GLD", "TQQQ", "EFA", "EEM", "TLT", "DBC"]
    trade_symbols = ["QLD", "IEF", "TQQQ", "GLD"]
    params = {'parts': [{'family': 'ratio_regime', 'symbols': ['SMH', 'SPY', 'QLD', 'IEF'], 'params': {'num': 'SMH', 'den': 'SPY', 'n': 200, 'risk_on': ['QLD'], 'risk_off': ['IEF']}, 'overlays': [], 'trade_symbols': ['QLD', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SMH', 'GLD', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 34, 'lookback': 252, 'q': 0.6, 'mode': 'rebound', 'trend': 200, 'freq': 'W', 'fast': 10}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'absorption_regime', 'symbols': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC', 'QLD'], 'params': {'members': ['SPY', 'EFA', 'EEM', 'TLT', 'GLD', 'DBC'], 'n': 63, 'top': 2, 'fast': 21, 'slow': 504, 'enter': 0.5, 'exit': 0.5, 'risk_on': 'QLD', 'risk_off': 'cash', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['QLD']}], 'risk_parity': False}
    overlays = []
