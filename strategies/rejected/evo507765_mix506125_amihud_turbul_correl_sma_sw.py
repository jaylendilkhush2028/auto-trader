"""Backlog idea #507765 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: ix437527_amihud_regime; sp24_turbulence_regime_498066; evo493729_auto486348_correlation_regime; sp24_sma_switch_495134 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 507765
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: ix437527_amihud_regime; sp24_turbulence_regime_498066; evo493729_auto486348_correlation_regime; sp24_sma_switch_495134 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["SPY", "IWM", "TQQQ", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "SMH", "QQQ", "IEF", "GLD", "QLD"]
    trade_symbols = ["TQQQ", "SMH", "XLP", "GLD", "QLD"]
    params = {'parts': [{'family': 'amihud_regime', 'symbols': ['SPY', 'IWM', 'TQQQ'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'cash', 'n': 42, 'lookback': 252, 'q': 0.8, 'mode': 'rebound', 'trend': 19, 'freq': 'W', 'fast': 3}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ']}, {'family': 'turbulence_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SMH'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'lookback': 252, 'smooth': 42, 'rank_n': 504, 'off_q': 0.8, 'on_q': 0.7, 'risk_on': 'SMH', 'risk_off': 'XLP', 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SMH', 'XLP']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'QQQ', 'IEF', 'TQQQ', 'GLD', 'SPY'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 9, 'lookback': 126, 'q': 0.6, 'trend': 80, 'freq': 'D'}, 'overlays': ['chandelier', 'crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'sma_switch', 'symbols': ['QQQ', 'TQQQ', 'GLD', 'IWM', 'QLD'], 'params': {'on': 'QQQ', 'n': 150, 'risk_on': ['QLD'], 'risk_off': ['GLD']}, 'overlays': ['atr_size'], 'trade_symbols': ['QLD', 'GLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
