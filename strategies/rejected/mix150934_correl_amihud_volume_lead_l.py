"""Backlog idea #150934 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_34634; sp6_amihud_regime_68203; sp7_volume_reversal_72826; sp7_lead_lag_71742.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 150934
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp2_correlation_regime_34634; sp6_amihud_regime_68203; sp7_volume_reversal_72826; sp7_lead_lag_71742."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "DIA", "IWM", "TQQQ", "SHY", "QQQ", "SPY", "GLD", "IEF", "HYG"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "IEF"]
    params = {'parts': [{'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'DIA', 'IWM', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['TQQQ']}, {'family': 'amihud_regime', 'symbols': ['DIA', 'TQQQ', 'SHY'], 'params': {'gauge': 'DIA', 'risk_on': 'TQQQ', 'risk_off': 'SHY', 'n': 25, 'lookback': 252, 'q': 0.99, 'mode': 'rebound', 'trend': 100, 'freq': 'D', 'fast': 5}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['QQQ', 'SPY', 'GLD', 'IEF'], 'params': {'gauge': 'QQQ', 'risk_on': 'SPY', 'risk_off': 'IEF', 'k': 2, 'vol_n': 50, 'hi': 2.0, 'lo': 1.0, 'move': 0.02, 'mode': 'filter', 'hold': 21, 'trend': 0, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'IEF']}, {'family': 'lead_lag', 'symbols': ['HYG', 'QQQ', 'SHY', 'SPY', 'IEF', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 94, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}], 'risk_parity': False}
    overlays = []
