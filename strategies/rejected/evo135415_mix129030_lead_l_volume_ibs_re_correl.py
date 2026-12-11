"""Backlog idea #135415 (blend). Generated from research/backlog.jsonl.

Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_24180; sp6_volume_reversal_68888; sp1_ibs_reversion_19255; sp8_correlation_regime_91373 | mutation: add overlay (only while SPY is above its 200-day).
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 135415
    family = "blend"
    description = "Random equal-risk blend of 4 market-beating ideas: sp1_lead_lag_24180; sp6_volume_reversal_68888; sp1_ibs_reversion_19255; sp8_correlation_regime_91373 | mutation: add overlay (only while SPY is above its 200-day)."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["HYG", "XLK", "SHY", "SPY", "XLY", "TQQQ", "GLD", "XLF", "XLE", "XLV", "XLP", "XLI", "XLU", "XLB", "UPRO", "TLT"]
    trade_symbols = ["TQQQ", "SHY", "SPY", "GLD"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['HYG', 'XLK', 'SHY', 'SPY', 'XLY', 'TQQQ'], 'params': {'leader': 'HYG', 'n': 40, 'risk_on': ['TQQQ'], 'risk_off': ['SHY'], 'invert': False}, 'overlays': ['market_trend'], 'trade_symbols': ['TQQQ', 'SHY']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'GLD'], 'params': {'gauge': 'SPY', 'risk_on': 'SPY', 'risk_off': 'GLD', 'k': 1, 'vol_n': 20, 'hi': 1.3, 'lo': 1.0, 'move': 0.02, 'mode': 'filter', 'hold': 3, 'trend': 50, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'ibs_reversion', 'symbols': ['TQQQ'], 'params': {'entry': 0.14, 'exit': 0.8, 'max_hold': 8, 'trend': 0}, 'overlays': [], 'trade_symbols': None}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'UPRO', 'TLT', 'SPY', 'SHY', 'GLD', 'TQQQ'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 21, 'lookback': 315, 'q': 0.99, 'trend': 100, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'GLD']}], 'risk_parity': True}
    overlays = ['market_trend']
