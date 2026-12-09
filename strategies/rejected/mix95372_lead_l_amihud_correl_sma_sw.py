"""Backlog idea #95372 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23089; sp6_amihud_regime_66768; sp2_correlation_regime_35802; sp6_sma_switch_61836.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 95372
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_23089; sp6_amihud_regime_66768; sp2_correlation_regime_35802; sp6_sma_switch_61836."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "IEF", "SPY", "XLY", "TQQQ", "IWM", "GLD", "TLT", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "QQQ", "SHY", "UPRO"]
    trade_symbols = ["TQQQ", "IEF", "TLT", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'IEF', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol', 'market_trend'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'amihud_regime', 'symbols': ['IWM', 'SPY', 'GLD', 'TLT', 'TQQQ'], 'params': {'gauge': 'IWM', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'n': 5, 'lookback': 504, 'q': 0.8, 'mode': 'rebound', 'trend': 0, 'freq': 'D', 'fast': 3}, 'overlays': [], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'SHY', 'UPRO', 'IEF', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'IEF', 'n': 21, 'lookback': 504, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'GLD', 'SPY', 'IWM', 'TQQQ'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['TQQQ'], 'risk_off': ['GLD']}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': False}
    overlays = []
