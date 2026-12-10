"""Backlog idea #112386 (blend). Generated from research/backlog.jsonl.

Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24046; auto57366_correlation_regime; sp9_vol_of_vol_regime_106533; ix86462_volume_reversal.
Why it might work: averaging several market-beating timing rules keeps the return but smooths drawdowns and crash days.
"""
from autotrader.families import BacklogStrategy


class Idea(BacklogStrategy):
    backlog_id = 112386
    family = "blend"
    description = "Random equal-weight blend of 4 market-beating ideas: sp1_lead_lag_24046; auto57366_correlation_regime; sp9_vol_of_vol_regime_106533; ix86462_volume_reversal."
    source = "Random combination of tested backlog ideas (portfolio diversification, Markowitz 1952)"
    symbols = ["LQD", "QQQ", "SHY", "TLT", "TQQQ", "SPY", "XLK", "XLF", "XLE", "XLV", "XLY", "XLP", "XLI", "XLU", "XLB", "IEF", "GLD"]
    trade_symbols = ["TQQQ", "TLT", "GLD", "SPY"]
    params = {'parts': [{'family': 'lead_lag', 'symbols': ['LQD', 'QQQ', 'SHY', 'TLT', 'TQQQ', 'SPY'], 'params': {'leader': 'LQD', 'n': 126, 'risk_on': ['TQQQ'], 'risk_off': ['TLT'], 'invert': False}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}, {'family': 'correlation_regime', 'symbols': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB', 'SPY', 'IEF', 'TQQQ', 'GLD'], 'params': {'members': ['XLK', 'XLF', 'XLE', 'XLV', 'XLY', 'XLP', 'XLI', 'XLU', 'XLB'], 'risk_on': 'TQQQ', 'risk_off': 'GLD', 'n': 15, 'lookback': 126, 'q': 0.85, 'trend': 0, 'freq': 'W'}, 'overlays': [], 'trade_symbols': ['TQQQ', 'GLD']}, {'family': 'vol_of_vol_regime', 'symbols': ['QQQ', 'SPY', 'GLD'], 'params': {'gauge': 'QQQ', 'risk_on': 'SPY', 'risk_off': 'GLD', 'vol_n': 5, 'vv_n': 21, 'kind': 'cv', 'lookback': 504, 'q': 0.75, 'mode': 'rising', 'target': 1.0, 'trend': 200, 'freq': 'D'}, 'overlays': [], 'trade_symbols': ['SPY', 'GLD']}, {'family': 'volume_reversal', 'symbols': ['SPY', 'TQQQ', 'TLT'], 'params': {'gauge': 'SPY', 'risk_on': 'TQQQ', 'risk_off': 'TLT', 'k': 5, 'vol_n': 160, 'hi': 1.2, 'lo': 0.9, 'move': 0.01, 'mode': 'filter', 'hold': 10, 'trend': 200, 'freq': 'D'}, 'overlays': ['crash_vol'], 'trade_symbols': ['TQQQ', 'TLT']}], 'risk_parity': False}
    overlays = []
