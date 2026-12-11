"""Backlog idea #138147 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23339; sp8_correlation_regime_91373; g_bscaled_style_200_tqqq_shy; sp7_ibs_reversion_70421 | mutation: add overlay (half size in high-volatility markets).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 138147
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_23339; sp8_correlation_regime_91373; g_bscaled_style_200_tqqq_shy; sp7_ibs_reversion_70421 | mutation: add overlay (half size in high-volatility markets)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "TLT", "GLD", "IEF", "TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "UPRO", "SHY", "IWD", "IWF", "IWN", "IWO", "MDY", "QLD"]
    trade_symbols = ["TQQQ", "IEF", "GLD", "SHY", "QLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'TLT', 'GLD', 'IEF', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['IEF'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'IEF']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 315, 'q': 0.99, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'breadth_scaled', 'symbols': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY', 'TQQQ', 'SHY'], 'params': {'members': ['IWD', 'IWF', 'IWN', 'IWO', 'MDY', 'SPY'], 'n': 200, 'target': 'TQQQ', 'safe': 'SHY'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'ibs_reversion', 'symbols': ['QLD', 'SPY'], 'params': {'entry': 0.098, 'exit': 0.8, 'max_hold': 20, 'trend': 0}, 'overlays': ['crash_vol'], 'trade_symbols': ['QLD']}], 'risk_parity': True}
    overlays = ['crash_vol']
