"""Backlog idea #150908 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: ix60587_amihud_regime; sp1_lead_lag_23087; sp7_volume_reversal_73113; auto57552_correlation_regime.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150908
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: ix60587_amihud_regime; sp1_lead_lag_23087; sp7_volume_reversal_73113; auto57552_correlation_regime."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["IWM", "UPRO", "TLT", "HYG", "QQQ", "SHY", "SPY", "TQQQ", "XLK", "IEF", "GLD", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB"]
    trade_symbols = ["UPRO", "TLT", "TQQQ", "XLK", "GLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['IWM', 'UPRO', 'TLT'], 'params': {'gauge': 'IWM', 'risk_on': 'UPRO', 'risk_off': 'TLT', 'n': 21, 'lookback': 202, 'q': 0.85, 'mode': 'rebound', 'trend': 200, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['UPRO', 'TLT']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'TLT', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'volume_reversal', 'symbols': ['IWM', 'XLK', 'IEF', 'SPY', 'TLT', 'GLD'], 'params': {'gauge': 'IWM', 'risk_on': 'XLK', 'risk_off': 'GLD', 'k': 1, 'vol_n': 200, 'hi': 1.5, 'lo': 0.9, 'move': 0.01, 'mode': 'filter', 'hold': 1, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['XLK', 'GLD']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 529, 'q': 0.8, 'trend': 0, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
